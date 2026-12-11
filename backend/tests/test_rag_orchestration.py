import os
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.models import (
    Document,
    DocumentChunk,
    DocumentChunkSource,
    DocumentIndexingJob,
    DocumentSegment,
    User,
)
from app.modules.rag.indexing_jobs import claim_next_job, recover_stale_jobs, retry_failed_job
from app.modules.rag.orchestration import (
    enqueue_indexing_job,
    index_claimed_job,
)


@pytest.fixture
def db_factory(client):
    from app.modules.documents import processing

    return processing.SessionLocal


def create_document(
    db: Session,
    *,
    segments: list[tuple[str, str, int, int | None]] | None = None,
) -> Document:
    user = User(
        email=f"{uuid4().hex}@rag-test.example",
        full_name="RAG Orchestration Test",
        password_hash="not-a-real-password-hash",
    )
    document = Document(
        user=user,
        original_filename="orchestration.txt",
        storage_key=f"{uuid4().hex}.txt",
        file_extension="txt",
        mime_type="text/plain",
        file_size_bytes=32,
        processing_status="completed",
    )
    db.add(document)
    db.flush()
    for ordinal, (text, source_kind, source_index, page_number) in enumerate(segments or []):
        db.add(
            DocumentSegment(
                document_id=document.id,
                ordinal=ordinal,
                text=text,
                source_kind=source_kind,
                source_index=source_index,
                page_number=page_number,
            )
        )
    db.flush()
    return document


def create_claim(db: Session, document: Document, version: str = "chunk-v1", now=None):
    job = enqueue_indexing_job(db, document_id=document.id, pipeline_version=version)
    assert job is not None
    db.commit()
    claim = claim_next_job(db, pipeline_version=version, now=now)
    assert claim is not None
    db.commit()
    return job.id, claim


def test_successful_indexing_persists_chunks_and_all_source_provenance(db_factory) -> None:
    with db_factory() as db:
        document = create_document(
            db,
            segments=[
                ("Page one text", "pdf_page", 2, 2),
                ("Page two text", "pdf_page", 3, 3),
            ],
        )
        _job_id, claim = create_claim(db, document)

        result = index_claimed_job(db, claim)
        assert result.status == "indexed"
        assert result.chunks_created == 2
        db.commit()

        chunks = db.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
            .order_by(DocumentChunk.ordinal)
        ).all()
        assert [chunk.text for chunk in chunks] == ["Page one text", "Page two text"]
        assert all(chunk.pipeline_version == "chunk-v1" for chunk in chunks)
        sources = db.scalars(
            select(DocumentChunkSource)
            .where(DocumentChunkSource.document_id == document.id)
            .order_by(DocumentChunkSource.ordinal)
        ).all()
        assert [
            (source.source_kind, source.source_index, source.page_number) for source in sources
        ] == [
            ("pdf_page", 2, 2),
            ("pdf_page", 3, 3),
        ]
        job = db.get(DocumentIndexingJob, _job_id)
        assert job.status == "indexed"
        assert job.claim_token is None


def test_empty_extracted_text_marks_job_failed_safely(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db)
        job_id, claim = create_claim(db, document)

        result = index_claimed_job(db, claim)
        db.commit()

        job = db.get(DocumentIndexingJob, job_id)
        assert result.status == "failed"
        assert result.error_code == "empty_extracted_text"
        assert job.status == "failed"
        assert job.last_error == "empty_extracted_text"
        assert (
            db.scalar(
                select(func.count())
                .select_from(DocumentChunk)
                .where(DocumentChunk.document_id == document.id)
            )
            == 0
        )


def test_duplicate_indexing_attempt_is_idempotent(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db, segments=[("Stable text", "txt_line", 1, None)])
        _job_id, claim = create_claim(db, document)

        first = index_claimed_job(db, claim)
        db.commit()
        count_before = db.scalar(
            select(func.count())
            .select_from(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
        )
        second = index_claimed_job(db, claim)
        db.commit()
        count_after = db.scalar(
            select(func.count())
            .select_from(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
        )

        assert first.status == "indexed"
        assert second.status == "stale_claim"
        assert count_before == count_after == 1


def test_successful_orchestration_does_not_commit_caller_transaction(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db, segments=[("Transactional text", "txt_line", 1, None)])
        job_id, claim = create_claim(db, document)

        result = index_claimed_job(db, claim)
        assert result.status == "indexed"
        db.rollback()
        db.expire_all()

        assert db.get(DocumentIndexingJob, job_id).status == "processing"
        assert (
            db.scalar(
                select(func.count())
                .select_from(DocumentChunk)
                .where(DocumentChunk.document_id == document.id)
            )
            == 0
        )


def test_partial_chunk_persistence_rolls_back_and_records_safe_failure(
    db_factory, monkeypatch: pytest.MonkeyPatch
) -> None:
    from app.modules.rag import orchestration

    original = orchestration._persist_chunks

    def fail_after_partial_write(db, document_id, pipeline_version, generated):
        original(db, document_id, pipeline_version, generated[:1])
        raise RuntimeError("provider key must never be persisted")

    monkeypatch.setattr(orchestration, "_persist_chunks", fail_after_partial_write)
    with db_factory() as db:
        document = create_document(
            db,
            segments=[
                ("Page one", "pdf_page", 1, 1),
                ("Page two", "pdf_page", 2, 2),
            ],
        )
        job_id, claim = create_claim(db, document)

        result = index_claimed_job(db, claim)
        db.commit()

        assert result.status == "failed"
        assert result.error_code == "chunk_persistence_failed"
        assert (
            db.scalar(
                select(func.count())
                .select_from(DocumentChunk)
                .where(DocumentChunk.document_id == document.id)
            )
            == 0
        )
        job = db.get(DocumentIndexingJob, job_id)
        assert job.status == "failed"
        assert job.last_error == "chunk_persistence_failed"
        assert "provider key" not in (job.last_error or "")


def test_failed_indexing_can_retry_and_succeed(db_factory, monkeypatch: pytest.MonkeyPatch) -> None:
    from app.modules.rag import orchestration

    original = orchestration._persist_chunks
    fail_once = True

    def fail_once_then_persist(db, document_id, pipeline_version, generated):
        nonlocal fail_once
        if fail_once:
            fail_once = False
            original(db, document_id, pipeline_version, generated[:1])
            raise RuntimeError("sensitive diagnostic")
        return original(db, document_id, pipeline_version, generated)

    monkeypatch.setattr(orchestration, "_persist_chunks", fail_once_then_persist)
    with db_factory() as db:
        document = create_document(
            db,
            segments=[("First page", "pdf_page", 1, 1), ("Second page", "pdf_page", 2, 2)],
        )
        job_id, first_claim = create_claim(db, document)
        first_result = index_claimed_job(db, first_claim)
        db.commit()
        assert first_result.status == "failed"

        assert retry_failed_job(db, job_id=job_id, max_attempts=3)
        db.commit()
        second_claim = claim_next_job(db, max_attempts=3)
        db.commit()
        assert second_claim is not None
        assert second_claim.attempt_count == 2

        second_result = index_claimed_job(db, second_claim)
        db.commit()
        assert second_result.status == "indexed"
        assert second_result.chunks_created == 2
        assert db.get(DocumentIndexingJob, job_id).status == "indexed"


def test_reindexing_new_pipeline_version_preserves_previous_chunks(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db, segments=[("Versioned text", "txt_line", 1, None)])
        _v1_id, v1_claim = create_claim(db, document, "chunk-v1")
        assert index_claimed_job(db, v1_claim).status == "indexed"
        db.commit()

        _v2_id, v2_claim = create_claim(db, document, "chunk-v2")
        assert index_claimed_job(db, v2_claim).status == "indexed"
        db.commit()

        chunks = db.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
            .order_by(DocumentChunk.pipeline_version)
        ).all()
        assert [chunk.pipeline_version for chunk in chunks] == ["chunk-v1", "chunk-v2"]
        assert chunks[0].id != chunks[1].id


def test_stale_claim_token_cannot_index_after_recovery(db_factory) -> None:
    old_claimed_at = datetime.now(UTC) - timedelta(hours=1)
    with db_factory() as db:
        document = create_document(db, segments=[("Stale claim text", "txt_line", 1, None)])
        job_id, claim = create_claim(db, document, now=old_claimed_at)

        assert (
            recover_stale_jobs(
                db,
                stale_before=datetime.now(UTC) - timedelta(minutes=30),
                max_attempts=3,
            )
            == 1
        )
        db.commit()

        result = index_claimed_job(db, claim)
        db.commit()
        assert result.status == "stale_claim"
        assert (
            db.scalar(
                select(func.count())
                .select_from(DocumentChunk)
                .where(DocumentChunk.document_id == document.id)
            )
            == 0
        )
        assert db.get(DocumentIndexingJob, job_id).status == "pending"


def test_document_deleted_before_indexing_leaves_no_orphan_chunks_or_jobs(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db, segments=[("Delete before index", "txt_line", 1, None)])
        job_id, claim = create_claim(db, document)
        document_id = document.id
        db.delete(document)
        db.commit()

        result = index_claimed_job(db, claim)
        assert result.status == "document_missing"
        assert db.get(DocumentIndexingJob, job_id) is None
        assert (
            db.scalar(
                select(func.count())
                .select_from(DocumentChunk)
                .where(DocumentChunk.document_id == document_id)
            )
            == 0
        )


def test_enqueue_is_idempotent_for_document_and_pipeline(db_factory) -> None:
    with db_factory() as db:
        document = create_document(db, segments=[("Already extracted", "txt_line", 1, None)])
        first = enqueue_indexing_job(db, document_id=document.id)
        db.flush()
        second = enqueue_indexing_job(db, document_id=document.id)
        assert first is second
        assert first.status == "pending"
        assert first.pipeline_version == "chunk-v1"
        db.rollback()


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="Set TEST_POSTGRES_URL to an isolated PostgreSQL database at the latest migration head",
)
def test_postgresql_orchestration_respects_outer_rollback() -> None:
    """Verify actual PostgreSQL savepoint and caller transaction behavior."""

    engine = create_engine(os.environ["TEST_POSTGRES_URL"], pool_pre_ping=True)
    user_id = uuid4()
    document_id = uuid4()
    job_id = uuid4()
    try:
        with Session(engine) as db:
            user = User(
                id=user_id,
                email=f"{user_id.hex}@orchestration-test.example",
                full_name="Synthetic orchestration test",
                password_hash="not-a-real-password-hash",
            )
            document = Document(
                id=document_id,
                user_id=user_id,
                original_filename="orchestration.txt",
                storage_key=f"{uuid4().hex}.txt",
                file_extension="txt",
                mime_type="text/plain",
                file_size_bytes=1,
                processing_status="completed",
            )
            db.add_all([user, document])
            db.flush()
            db.add(
                DocumentSegment(
                    document_id=document_id,
                    ordinal=0,
                    text="PostgreSQL transactional test",
                    source_kind="txt_line",
                    source_index=1,
                )
            )
            db.add(
                DocumentIndexingJob(
                    id=job_id,
                    document_id=document_id,
                    pipeline_version="pg-transaction-v1",
                )
            )
            db.commit()

        with Session(engine) as db:
            claim = claim_next_job(db, pipeline_version="pg-transaction-v1")
            assert claim is not None
            db.commit()

        with Session(engine) as db:
            result = index_claimed_job(db, claim)
            assert result.status == "indexed"
            db.rollback()

        with Session(engine) as db:
            assert db.get(DocumentIndexingJob, job_id).status == "processing"
            assert (
                db.scalar(
                    select(func.count())
                    .select_from(DocumentChunk)
                    .where(DocumentChunk.document_id == document_id)
                )
                == 0
            )
            result = index_claimed_job(db, claim)
            assert result.status == "indexed"
            db.commit()

        with Session(engine) as db:
            assert db.get(DocumentIndexingJob, job_id).status == "indexed"
            assert (
                db.scalar(
                    select(func.count())
                    .select_from(DocumentChunk)
                    .where(DocumentChunk.document_id == document_id)
                )
                == 1
            )
    finally:
        with Session(engine) as db:
            user = db.get(User, user_id)
            if user is not None:
                db.delete(user)
                db.commit()
        engine.dispose()
