"""Deterministic regression tests for Phase 8.3.2 document-specific indexing reliability.

Note on SQLite vs PostgreSQL:
- SQLite in-memory tests validate SQL filtering, state-machine transitions, ownership
  boundaries, concurrent-claim exclusivity, bounded `"processing"` wait behavior,
  `IntegrityError` recovery, and relational-only on-demand chunking semantics.
- Real PostgreSQL row-level locking (`FOR UPDATE SKIP LOCKED`) concurrency is covered
  when `TEST_POSTGRES_URL` is configured.
"""

import os
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from uuid import UUID, uuid4

import pytest
from sqlalchemy import create_engine, event, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import Settings
from app.db.base import Base
from app.models import (
    Document,
    DocumentChunk,
    DocumentIndexingJob,
    DocumentSegment,
    User,
)
from app.modules.intelligence.extraction import DocumentIntelligenceService
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.generation import MockGenerationProvider
from app.modules.rag.hybrid_retrieval import retrieve_hybrid
from app.modules.rag.indexing_jobs import (
    claim_document_job,
    fail_job,
)
from app.modules.rag.orchestration import (
    enqueue_indexing_job,
    ensure_document_chunks,
    index_claimed_job,
)
from app.modules.rag.vector_store import VectorSearchResult


@pytest.fixture
def sqlite_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, "connect")
    def enable_sqlite_foreign_keys(connection, _record) -> None:
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


def _create_user_and_doc(
    db: Session,
    *,
    email: str,
    filename: str = "doc.txt",
    processing_status: str = "completed",
    segments: list[tuple[str, str, int, int | None]] | None = None,
) -> tuple[User, Document]:
    user = User(
        id=uuid4(),
        email=email,
        full_name="Reliability Test User",
        password_hash="hashed_pw",
        is_active=True,
    )
    doc = Document(
        id=uuid4(),
        user=user,
        original_filename=filename,
        storage_key=f"{uuid4().hex}-{filename}",
        file_extension=filename.rsplit(".", 1)[-1],
        mime_type="text/plain",
        file_size_bytes=128,
        processing_status=processing_status,
    )
    db.add_all([user, doc])
    db.flush()
    for ordinal, (text, source_kind, source_index, page_number) in enumerate(segments or []):
        db.add(
            DocumentSegment(
                document_id=doc.id,
                ordinal=ordinal,
                text=text,
                source_kind=source_kind,
                source_index=source_index,
                page_number=page_number,
            )
        )
    db.flush()
    return user, doc


def test_claim_document_job_claims_only_target_document(sqlite_engine) -> None:
    base_time = datetime(2026, 12, 4, 10, 0, tzinfo=UTC)
    with Session(sqlite_engine) as db:
        user_a, doc_a = _create_user_and_doc(db, email="a@example.test", filename="a.txt")
        user_b, doc_b = _create_user_and_doc(db, email="b@example.test", filename="b.txt")

        job_a = DocumentIndexingJob(
            document_id=doc_a.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            status="pending",
            created_at=base_time,
        )
        job_b = DocumentIndexingJob(
            document_id=doc_b.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            status="pending",
            created_at=base_time + timedelta(minutes=5),
        )
        db.add_all([job_a, job_b])
        db.commit()

        # Requesting doc_b explicitly must claim doc_b even though doc_a is older.
        claim_b = claim_document_job(
            db,
            document_id=doc_b.id,
            owner_id=user_b.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            now=base_time + timedelta(minutes=6),
        )
        assert claim_b is not None
        assert claim_b.document_id == doc_b.id
        assert claim_b.job_id == job_b.id
        db.commit()

        refreshed_a = db.get(DocumentIndexingJob, job_a.id)
        refreshed_b = db.get(DocumentIndexingJob, job_b.id)
        assert refreshed_a is not None and refreshed_a.status == "pending"
        assert refreshed_a.attempt_count == 0
        assert refreshed_b is not None and refreshed_b.status == "processing"
        assert refreshed_b.attempt_count == 1


def test_cross_user_isolation_blocks_claim_ensure_and_intelligence(sqlite_engine) -> None:
    with Session(sqlite_engine) as db:
        owner, doc = _create_user_and_doc(
            db,
            email="owner@example.test",
            filename="notice.pdf",
            segments=[("Submit thesis draft by 2026-12-20.", "pdf_page", 1, 1)],
        )
        other, _ = _create_user_and_doc(db, email="intruder@example.test", filename="other.txt")
        job = enqueue_indexing_job(
            db, document_id=doc.id, pipeline_version=DEFAULT_PIPELINE_VERSION
        )
        assert job is not None
        db.commit()

        # Cross-user claim must fail cleanly.
        assert (
            claim_document_job(
                db,
                document_id=doc.id,
                owner_id=other.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            is None
        )
        db.rollback()

        # Cross-user ensure_document_chunks must return [] without creating chunks or touching job.
        assert (
            ensure_document_chunks(
                db,
                document_id=doc.id,
                owner_id=other.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            == []
        )
        refreshed_job = db.get(DocumentIndexingJob, job.id)
        assert refreshed_job is not None and refreshed_job.status == "pending"
        assert (
            db.scalar(
                select(func.count(DocumentChunk.id)).where(DocumentChunk.document_id == doc.id)
            )
            == 0
        )

        # Cross-user DocumentIntelligenceService must reject with PermissionError.
        provider = MockGenerationProvider()
        service = DocumentIntelligenceService(provider)
        with pytest.raises(PermissionError):
            service.extract_from_document(db, doc, other.id)


def test_duplicate_claim_rejected_and_concurrent_processing_wait_succeeds(sqlite_engine) -> None:
    SessionFactory = sessionmaker(bind=sqlite_engine, autoflush=False, expire_on_commit=False)

    with SessionFactory() as db:
        user, doc = _create_user_and_doc(
            db,
            email="waiter@example.test",
            filename="schedule.pdf",
            segments=[
                ("Semester project submission deadline is 15 December 2026.", "pdf_page", 1, 2)
            ],
        )
        job = enqueue_indexing_job(
            db, document_id=doc.id, pipeline_version=DEFAULT_PIPELINE_VERSION
        )
        assert job is not None
        db.commit()

        first_claim = claim_document_job(
            db,
            document_id=doc.id,
            owner_id=user.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        assert first_claim is not None
        db.commit()

        # Second claim on the same in-flight job returns None.
        second_claim = claim_document_job(
            db,
            document_id=doc.id,
            owner_id=user.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        assert second_claim is None

    # Simulate Worker 1 finishing indexing shortly after Request 2 enters ensure_document_chunks.
    def finish_first_worker() -> None:
        import time

        time.sleep(0.06)
        with SessionFactory() as worker_db:
            result = index_claimed_job(worker_db, first_claim)
            assert result.status == "indexed"
            worker_db.commit()

    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(finish_first_worker)
        with SessionFactory() as reader_db:
            chunks = ensure_document_chunks(
                reader_db,
                document_id=doc.id,
                owner_id=user.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
                wait_timeout_seconds=1.5,
            )
        future.result(timeout=5)

    assert len(chunks) >= 1
    assert "Semester project submission" in chunks[0].text
    with SessionFactory() as verify_db:
        job_count = verify_db.scalar(
            select(func.count(DocumentIndexingJob.id)).where(
                DocumentIndexingJob.document_id == doc.id
            )
        )
        assert job_count == 1


def test_ensure_document_chunks_handles_enqueue_integrity_error_race(
    sqlite_engine, monkeypatch
) -> None:
    SessionFactory = sessionmaker(bind=sqlite_engine, autoflush=False, expire_on_commit=False)
    with SessionFactory() as db:
        user, doc = _create_user_and_doc(
            db,
            email="race@example.test",
            filename="race.txt",
            segments=[("Exam schedule released on 2026-12-10.", "paragraph", 1, None)],
        )
        db.commit()

    import app.modules.rag.orchestration as orch

    original_enqueue = orch.enqueue_indexing_job

    def racing_enqueue(
        db: Session,
        *,
        document_id: UUID,
        pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    ):
        # Simulate another concurrent request inserting and finishing the job first,
        # while our enqueue hits IntegrityError on uq_document_indexing_jobs_active.
        with SessionFactory() as peer_db:
            original_enqueue(
                peer_db, document_id=document_id, pipeline_version=pipeline_version
            )
            peer_db.commit()
            peer_claim = claim_document_job(
                peer_db,
                document_id=document_id,
                pipeline_version=pipeline_version,
            )
            assert peer_claim is not None
            peer_db.commit()
            index_claimed_job(peer_db, peer_claim)
            peer_db.commit()
        raise IntegrityError("INSERT INTO document_indexing_jobs ...", {}, Exception("unique race"))

    monkeypatch.setattr(orch, "enqueue_indexing_job", racing_enqueue)

    with SessionFactory() as db:
        chunks = ensure_document_chunks(
            db,
            document_id=doc.id,
            owner_id=user.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
    assert len(chunks) >= 1
    assert "Exam schedule released" in chunks[0].text


def test_deleted_and_non_completed_document_safety(sqlite_engine) -> None:
    with Session(sqlite_engine) as db:
        user, processing_doc = _create_user_and_doc(
            db,
            email="incomplete@example.test",
            filename="uploading.pdf",
            processing_status="processing",
            segments=[("Partial text", "pdf_page", 1, 1)],
        )
        _, failed_doc = _create_user_and_doc(
            db,
            email="failed@example.test",
            filename="broken.pdf",
            processing_status="failed",
        )
        db.commit()

        assert (
            ensure_document_chunks(
                db,
                document_id=uuid4(),
                owner_id=user.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            == []
        )
        assert (
            ensure_document_chunks(
                db,
                document_id=processing_doc.id,
                owner_id=user.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            == []
        )
        assert (
            ensure_document_chunks(
                db,
                document_id=failed_doc.id,
                owner_id=user.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
            )
            == []
        )
        assert db.scalar(select(func.count(DocumentIndexingJob.id))) == 0
        assert db.scalar(select(func.count(DocumentChunk.id))) == 0


def test_failed_job_recovery_and_terminal_failure_limits(sqlite_engine) -> None:
    with Session(sqlite_engine) as db:
        user_ok, doc_ok = _create_user_and_doc(
            db,
            email="retry@example.test",
            filename="retry.pdf",
            segments=[("Project demo on 2026-12-22 at 10:00 AM.", "pdf_page", 1, 1)],
        )
        job_ok = enqueue_indexing_job(
            db, document_id=doc_ok.id, pipeline_version=DEFAULT_PIPELINE_VERSION
        )
        assert job_ok is not None
        db.commit()
        claim_ok = claim_document_job(
            db,
            document_id=doc_ok.id,
            owner_id=user_ok.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        assert claim_ok is not None
        assert (
            fail_job(
                db,
                job_id=claim_ok.job_id,
                claim_token=claim_ok.claim_token,
                error_code="transient_db_disconnect",
            )
            is True
        )
        db.commit()

        # Non-retryable / exhausted cases:
        user_empty, doc_empty = _create_user_and_doc(
            db,
            email="empty@example.test",
            filename="empty.pdf",
            segments=[],
        )
        job_empty = enqueue_indexing_job(
            db, document_id=doc_empty.id, pipeline_version=DEFAULT_PIPELINE_VERSION
        )
        assert job_empty is not None
        db.commit()
        claim_empty = claim_document_job(
            db,
            document_id=doc_empty.id,
            owner_id=user_empty.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
        )
        assert claim_empty is not None
        assert (
            fail_job(
                db,
                job_id=claim_empty.job_id,
                claim_token=claim_empty.claim_token,
                error_code="empty_extracted_text",
            )
            is True
        )
        db.commit()

        user_exhausted, doc_exhausted = _create_user_and_doc(
            db,
            email="exhausted@example.test",
            filename="exhausted.pdf",
            segments=[("Some text", "pdf_page", 1, 1)],
        )
        exhausted_job = DocumentIndexingJob(
            document_id=doc_exhausted.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            status="failed",
            attempt_count=3,
            last_error="repeated_timeout",
        )
        db.add(exhausted_job)
        db.commit()

        # Transient failed job recovers cleanly.
        recovered_chunks = ensure_document_chunks(
            db,
            document_id=doc_ok.id,
            owner_id=user_ok.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            max_attempts=3,
        )
        assert len(recovered_chunks) >= 1
        assert db.get(DocumentIndexingJob, job_ok.id).status == "indexed"

        # empty_extracted_text and exhausted jobs stay stopped without looping.
        assert (
            ensure_document_chunks(
                db,
                document_id=doc_empty.id,
                owner_id=user_empty.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
                max_attempts=3,
            )
            == []
        )
        assert db.get(DocumentIndexingJob, job_empty.id).attempt_count == 1
        assert (
            ensure_document_chunks(
                db,
                document_id=doc_exhausted.id,
                owner_id=user_exhausted.id,
                pipeline_version=DEFAULT_PIPELINE_VERSION,
                max_attempts=3,
            )
            == []
        )
        assert db.get(DocumentIndexingJob, exhausted_job.id).attempt_count == 3


def test_intelligence_on_demand_chunking_relational_only_and_hybrid_bm25_fallback(
    sqlite_engine, monkeypatch
) -> None:
    import app.modules.rag.chroma_store as chroma_mod
    import app.modules.rag.gemini as gemini_mod

    class ExplodingEmbeddingProvider:
        def __init__(self, *args, **kwargs):
            raise AssertionError(
                "GeminiEmbeddingProvider must not be called during relational chunking"
            )

    class ExplodingChromaStore:
        def __init__(self, *args, **kwargs):
            raise AssertionError("ChromaVectorStore must not be called during relational chunking")

    monkeypatch.setattr(gemini_mod, "GeminiEmbeddingProvider", ExplodingEmbeddingProvider)
    monkeypatch.setattr(chroma_mod, "ChromaVectorStore", ExplodingChromaStore)

    with Session(sqlite_engine) as db:
        user, doc = _create_user_and_doc(
            db,
            email="intel@example.test",
            filename="presentation.pdf",
            segments=[
                (
                    "Final Year Project Review will be conducted by Anna University on "
                    "28 December 2026. Students must submit final slides before 25 December 2026.",
                    "pdf_page",
                    3,
                    3,
                )
            ],
        )
        db.commit()

        class FakeIntelligenceProvider:
            def generate_grounded_answer(
                self, prompt: str, *, system_instruction: str | None = None
            ) -> str:
                return """
                [
                  {
                    "item_type": "deadline",
                    "title": "Submit final slides",
                    "description": "Students must submit final slides before 25 December 2026.",
                    "raw_date_str": "25 December 2026",
                    "action_required": "Submit final slides",
                    "passage_index": 1,
                    "supporting_quote": "Students must submit final slides before 25 December 2026."
                  }
                ]
                """

        service = DocumentIntelligenceService(FakeIntelligenceProvider())
        items = service.extract_from_document(db, doc, user.id, user_timezone="Asia/Kolkata")
        assert len(items) == 1
        assert items[0].item_type == "deadline"
        assert items[0].page_number == 3

        # Relational chunks were created without calling embeddings or vector storage.
        chunks = db.scalars(
            select(DocumentChunk).where(DocumentChunk.document_id == doc.id)
        ).all()
        assert len(chunks) == 1

        # Verify that if vectors do NOT exist in ChromaDB, hybrid retrieval still succeeds
        # via BM25 lexical fallback rather than claiming missing vectors exist.
        class MockQueryEmbedder:
            def embed_query(self, text: str) -> list[float]:
                return [1.0] + [0.0] * 767

        class EmptyVectorStore:
            def initialize(self) -> None:
                return None

            def search(self, query_vector: list[float], **kwargs) -> list[VectorSearchResult]:
                return []

        hybrid_hits = retrieve_hybrid(
            db,
            "final slides deadline December",
            owner_id=user.id,
            document_id=doc.id,
            pipeline_version=DEFAULT_PIPELINE_VERSION,
            provider=MockQueryEmbedder(),
            store=EmptyVectorStore(),
            settings=Settings(_env_file=None),
        )
        assert len(hybrid_hits) == 1
        assert hybrid_hits[0].dense_rank is None
        assert hybrid_hits[0].bm25_rank == 1
        assert "final slides" in hybrid_hits[0].text


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="PostgreSQL URL required for real FOR UPDATE SKIP LOCKED row-lock concurrency tests",
)
def test_postgres_concurrent_document_claim_and_ensure_wait() -> None:
    engine = create_engine(os.environ["TEST_POSTGRES_URL"], pool_pre_ping=True)
    Base.metadata.create_all(engine)
    SessionFactory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    created_user_id: UUID | None = None
    try:
        with SessionFactory() as db:
            user, doc = _create_user_and_doc(
                db,
                email=f"pg-{uuid4().hex}@example.test",
                filename="pg_concurrency.pdf",
                segments=[("Concurrent thesis defense notice on 2026-12-30.", "pdf_page", 1, 1)],
            )
            created_user_id = user.id
            job = enqueue_indexing_job(
                db, document_id=doc.id, pipeline_version=DEFAULT_PIPELINE_VERSION
            )
            assert job is not None
            db.commit()
            doc_id = doc.id

        barrier = Barrier(2)

        def worker_ensure() -> int:
            barrier.wait(timeout=5)
            with SessionFactory() as s:
                chunks = ensure_document_chunks(
                    s,
                    document_id=doc_id,
                    owner_id=created_user_id,
                    pipeline_version=DEFAULT_PIPELINE_VERSION,
                    wait_timeout_seconds=3.0,
                )
                return len(chunks)

        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(worker_ensure)
            f2 = pool.submit(worker_ensure)
            c1 = f1.result(timeout=10)
            c2 = f2.result(timeout=10)

        assert c1 >= 1 and c2 >= 1
        with SessionFactory() as verify_db:
            assert (
                verify_db.scalar(
                    select(func.count(DocumentIndexingJob.id)).where(
                        DocumentIndexingJob.document_id == doc_id
                    )
                )
                == 1
            )
            complete_count = verify_db.scalar(
                select(func.count(DocumentIndexingJob.id)).where(
                    DocumentIndexingJob.document_id == doc_id,
                    DocumentIndexingJob.status == "indexed",
                )
            )
            assert complete_count == 1
    finally:
        if created_user_id is not None:
            with SessionFactory() as cleanup_db:
                owner = cleanup_db.get(User, created_user_id)
                if owner is not None:
                    cleanup_db.delete(owner)
                    cleanup_db.commit()
        engine.dispose()
