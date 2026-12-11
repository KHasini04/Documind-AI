import importlib.util
from pathlib import Path
from uuid import uuid4

import pytest
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, event, insert, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models import (
    Document,
    DocumentChunk,
    DocumentChunkSource,
    DocumentIndexingJob,
    DocumentSegment,
    User,
)
from app.modules.rag.chunking import ChunkingConfig, chunk_document_segments


@pytest.fixture
def db_engine():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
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


def create_document(db: Session, *, email: str = "owner@example.test") -> tuple[User, Document]:
    user = User(email=email, full_name="Test Owner", password_hash="test-hash")
    document = Document(
        user=user,
        original_filename="source.txt",
        storage_key=f"{uuid4().hex}.txt",
        file_extension="txt",
        mime_type="text/plain",
        file_size_bytes=10,
    )
    db.add(document)
    db.flush()
    return user, document


def make_chunk_rows(
    db: Session, document: Document, config: ChunkingConfig | None = None
) -> list[DocumentChunk]:
    segments = [
        DocumentSegment(
            document_id=document.id,
            ordinal=index,
            text=text,
            source_kind="txt_line",
            source_index=index + 1,
        )
        for index, text in enumerate(("A short first line", "A short second line"))
    ]
    db.add_all(segments)
    db.flush()
    generated = chunk_document_segments(segments, config)
    rows = []
    for chunk in generated:
        row = DocumentChunk(
            id=chunk.id,
            document_id=chunk.document_id,
            pipeline_version="chunk-v1",
            ordinal=chunk.ordinal,
            text=chunk.text,
        )
        row.sources = [
            DocumentChunkSource(
                document_id=chunk.document_id,
                source_segment_id=source.segment_id,
                ordinal=index,
                source_kind=source.source_kind,
                source_index=source.source_index,
                page_number=source.page_number,
            )
            for index, source in enumerate(chunk.sources)
        ]
        rows.append(row)
    return rows


def test_chunk_persistence_retrieval_and_multiple_chunks_per_document(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        rows = make_chunk_rows(db, document)
        db.add_all(rows)
        db.commit()

        loaded = db.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
            .order_by(DocumentChunk.ordinal)
        ).all()

        assert len(loaded) == 1
        assert loaded[0].text == "A short first line\n\nA short second line"
        assert loaded[0].pipeline_version == "chunk-v1"
        assert [source.source_index for source in loaded[0].sources] == [1, 2]
        assert [source.source_segment_id for source in loaded[0].sources] == [
            segment.id for segment in document.segments
        ]


def test_multiple_chunks_can_be_persisted_for_one_document(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        rows = make_chunk_rows(db, document, ChunkingConfig(chunk_size=8, chunk_overlap=2))
        assert len(rows) > 1
        db.add_all(rows)
        db.commit()

        loaded = db.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.document_id == document.id)
            .order_by(DocumentChunk.ordinal)
        ).all()

        assert len(loaded) == len(rows)
        assert [chunk.ordinal for chunk in loaded] == list(range(len(rows)))
        assert all(chunk.document_id == document.id for chunk in loaded)


def test_chunk_id_and_document_version_ordinal_uniqueness(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        chunks = make_chunk_rows(db, document)
        db.add(chunks[0])
        db.commit()
        with pytest.raises(IntegrityError):
            db.execute(
                insert(DocumentChunk).values(
                    id=chunks[0].id,
                    document_id=document.id,
                    pipeline_version="chunk-v1",
                    ordinal=0,
                    text="duplicate ID",
                )
            )
        db.rollback()

        with pytest.raises(IntegrityError):
            db.execute(
                insert(DocumentChunk).values(
                    id="different-deterministic-id",
                    document_id=document.id,
                    pipeline_version="chunk-v1",
                    ordinal=0,
                    text="duplicate ordinal",
                )
            )


def test_chunk_provenance_rejects_source_segment_from_another_document(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        _other_user, other_document = create_document(db, email="other@example.test")
        chunks = make_chunk_rows(db, document)
        other_segment = DocumentSegment(
            document_id=other_document.id,
            ordinal=0,
            text="Private other-user text",
            source_kind="txt_line",
            source_index=1,
        )
        db.add(other_segment)
        db.flush()
        chunk = chunks[0]
        chunk.sources = [
            DocumentChunkSource(
                document_id=document.id,
                source_segment_id=other_segment.id,
                ordinal=0,
                source_kind="txt_line",
                source_index=1,
            )
        ]
        db.add(chunk)
        with pytest.raises(IntegrityError):
            db.commit()


def test_index_job_lifecycle_retry_and_attempt_count(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        job = DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1")
        db.add(job)
        db.commit()

        job.start_attempt()
        db.commit()
        assert job.status == "processing"
        assert job.attempt_count == 1
        assert job.started_at is not None

        job.mark_failed("provider_unavailable")
        db.commit()
        assert job.status == "failed"
        assert job.completed_at is not None
        assert job.last_error == "provider_unavailable"

        job.queue_retry()
        job.start_attempt()
        db.commit()
        assert job.status == "processing"
        assert job.attempt_count == 2
        assert job.last_error is None

        job.mark_indexed()
        db.commit()
        assert job.status == "indexed"
        assert job.completed_at is not None


def test_job_rejects_raw_error_text_and_invalid_transitions(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        job = DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1")
        db.add(job)
        db.flush()
        with pytest.raises(ValueError, match="processing indexing jobs"):
            job.mark_indexed()
        job.start_attempt()
        with pytest.raises(ValueError, match="safe error code"):
            job.mark_failed("provider key: super-secret")


def test_duplicate_active_jobs_blocked_and_new_pipeline_version_allowed(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        db.add(DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1"))
        db.commit()
        db.add(DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1"))
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()

        db.add(DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v2"))
        db.commit()
        assert db.scalar(
            select(DocumentIndexingJob).where(DocumentIndexingJob.document_id == document.id)
        )


def test_document_deletion_cascades_chunks_sources_jobs_and_segments(db_engine) -> None:
    with Session(db_engine) as db:
        _user, document = create_document(db)
        chunks = make_chunk_rows(db, document)
        job = DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1")
        db.add_all([*chunks, job])
        db.commit()
        document_id = document.id
        db.delete(document)
        db.commit()

        assert (
            db.scalar(select(DocumentChunk).where(DocumentChunk.document_id == document_id)) is None
        )
        assert (
            db.scalar(
                select(DocumentChunkSource).where(DocumentChunkSource.document_id == document_id)
            )
            is None
        )
        assert (
            db.scalar(
                select(DocumentIndexingJob).where(DocumentIndexingJob.document_id == document_id)
            )
            is None
        )
        assert (
            db.scalar(select(DocumentSegment).where(DocumentSegment.document_id == document_id))
            is None
        )


def test_owner_scoped_chunk_query_keeps_users_isolated(db_engine) -> None:
    with Session(db_engine) as db:
        owner, own_document = create_document(db)
        other_user, other_document = create_document(db, email="second@example.test")
        db.add_all([*make_chunk_rows(db, own_document), *make_chunk_rows(db, other_document)])
        db.commit()

        own_chunks = db.scalars(
            select(DocumentChunk)
            .join(Document, Document.id == DocumentChunk.document_id)
            .where(Document.user_id == owner.id)
        ).all()
        assert len(own_chunks) == 1
        assert all(chunk.document_id == own_document.id for chunk in own_chunks)
        assert all(chunk.document_id != other_document.id for chunk in own_chunks)
        assert other_user.id != owner.id


def test_rag_revisions_upgrade_and_downgrade_on_existing_sqlite_schema() -> None:
    backend_root = Path(__file__).resolve().parents[1]
    revisions_dir = backend_root / "migrations" / "versions"
    connection_engine = create_engine("sqlite://")
    with connection_engine.begin() as connection:
        context = MigrationContext.configure(connection)
        with Operations.context(context):
            for revision_name in (
                "0001_foundation",
                "0002_auth_users_sessions",
                "0003_documents_and_text",
                "0004_activity_events",
                "0005_document_chunks_and_index_jobs",
                "0006_index_job_claim_leases",
                "0007_password_reset",
            ):
                migration_path = revisions_dir / f"{revision_name}.py"
                spec = importlib.util.spec_from_file_location(revision_name, migration_path)
                assert spec is not None and spec.loader is not None
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                module.upgrade()

        inspector = inspect(connection)
        assert {
            "document_chunks",
            "document_chunk_sources",
            "document_indexing_jobs",
        }.issubset(inspector.get_table_names())
        assert compare_metadata(MigrationContext.configure(connection), Base.metadata) == []

        with Operations.context(MigrationContext.configure(connection)):
            for revision_name in (
                "0007_password_reset",
                "0006_index_job_claim_leases",
                "0005_document_chunks_and_index_jobs",
            ):
                migration_path = revisions_dir / f"{revision_name}.py"
                spec = importlib.util.spec_from_file_location(
                    f"{revision_name}_downgrade", migration_path
                )
                assert spec is not None and spec.loader is not None
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                module.downgrade()

        inspector = inspect(connection)
        assert "document_chunks" not in inspector.get_table_names()
        assert "document_chunk_sources" not in inspector.get_table_names()
        assert "document_indexing_jobs" not in inspector.get_table_names()
        assert "documents" in inspector.get_table_names()
        assert "document_text_segments" in inspector.get_table_names()
    connection_engine.dispose()
