"""Orchestrate persistence of extracted segments into versioned chunks."""

import time
from dataclasses import dataclass
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models import (
    Document,
    DocumentChunk,
    DocumentChunkSource,
    DocumentIndexingJob,
    DocumentSegment,
)
from app.modules.rag.chunking import (
    DEFAULT_PIPELINE_VERSION,
    ChunkingConfig,
    chunk_document_segments,
)
from app.modules.rag.chunking import (
    DocumentChunk as ChunkData,
)
from app.modules.rag.indexing_jobs import (
    JobClaim,
    claim_document_job,
    complete_job,
    fail_job,
    retry_failed_job,
)


@dataclass(frozen=True, slots=True)
class IndexingResult:
    status: str
    document_id: UUID
    pipeline_version: str
    chunks_created: int = 0
    error_code: str | None = None


class ChunkVersionConflict(Exception):
    """Persisted chunks for one version do not match deterministic output."""


class ClaimLost(Exception):
    """The claim token no longer owns the processing job."""


def enqueue_indexing_job(
    db: Session,
    *,
    document_id: UUID,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
) -> DocumentIndexingJob | None:
    """Ensure one job record exists for a document/pipeline version.

    This only creates the pending record; it never performs chunking. It is
    intended to share the extraction-success transaction so saved segments
    cannot be left without their initial indexing job.
    """

    existing = db.scalar(
        select(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.document_id == document_id,
            DocumentIndexingJob.pipeline_version == pipeline_version,
        )
        .order_by(DocumentIndexingJob.created_at, DocumentIndexingJob.id)
        .limit(1)
    )
    if existing is not None:
        return existing
    document_exists = db.scalar(select(Document.id).where(Document.id == document_id))
    if document_exists is None:
        return None
    job = DocumentIndexingJob(document_id=document_id, pipeline_version=pipeline_version)
    db.add(job)
    return job


def index_claimed_job(db: Session, claim: JobClaim) -> IndexingResult:
    """Chunk and persist a claimed job without committing the caller session.

    The caller should use a fresh transaction for this operation and commit the
    returned result. A savepoint makes chunk inserts and the successful status
    transition atomic relative to the caller's outer transaction.
    """

    document = db.scalar(select(Document).where(Document.id == claim.document_id).with_for_update())
    if document is None:
        return IndexingResult("document_missing", claim.document_id, claim.pipeline_version)

    job = db.scalar(
        select(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.id == claim.job_id,
            DocumentIndexingJob.document_id == claim.document_id,
            DocumentIndexingJob.pipeline_version == claim.pipeline_version,
            DocumentIndexingJob.status == "processing",
            DocumentIndexingJob.claim_token == claim.claim_token,
        )
        .with_for_update()
    )
    if job is None:
        return IndexingResult("stale_claim", claim.document_id, claim.pipeline_version)
    if document.processing_status != "completed":
        failed = fail_job(
            db,
            job_id=claim.job_id,
            claim_token=claim.claim_token,
            error_code="document_not_ready",
        )
        return IndexingResult(
            "failed" if failed else "stale_claim",
            claim.document_id,
            claim.pipeline_version,
            error_code="document_not_ready" if failed else None,
        )

    segments = db.scalars(
        select(DocumentSegment)
        .where(DocumentSegment.document_id == claim.document_id)
        .order_by(DocumentSegment.ordinal)
    ).all()
    if not segments or not any(segment.text.strip() for segment in segments):
        failed = fail_job(
            db,
            job_id=claim.job_id,
            claim_token=claim.claim_token,
            error_code="empty_extracted_text",
        )
        return IndexingResult(
            "failed" if failed else "stale_claim",
            claim.document_id,
            claim.pipeline_version,
            error_code="empty_extracted_text" if failed else None,
        )

    try:
        generated = chunk_document_segments(
            segments, ChunkingConfig(pipeline_version=job.pipeline_version)
        )
    except (ValueError, TypeError):
        failed = fail_job(
            db,
            job_id=claim.job_id,
            claim_token=claim.claim_token,
            error_code="chunk_generation_failed",
        )
        return IndexingResult(
            "failed" if failed else "stale_claim",
            claim.document_id,
            claim.pipeline_version,
            error_code="chunk_generation_failed" if failed else None,
        )

    if not generated:
        failed = fail_job(
            db,
            job_id=claim.job_id,
            claim_token=claim.claim_token,
            error_code="empty_extracted_text",
        )
        return IndexingResult(
            "failed" if failed else "stale_claim",
            claim.document_id,
            claim.pipeline_version,
            error_code="empty_extracted_text" if failed else None,
        )

    try:
        _ensure_sqlite_outer_transaction(db)
        with db.begin_nested():
            created = _persist_chunks(db, claim.document_id, job.pipeline_version, generated)
            if not complete_job(
                db,
                job_id=claim.job_id,
                claim_token=claim.claim_token,
            ):
                raise ClaimLost
            db.flush()
    except ClaimLost:
        return IndexingResult("stale_claim", claim.document_id, claim.pipeline_version)
    except ChunkVersionConflict:
        code = "chunk_version_conflict"
    except Exception:
        # Do not persist raw exceptions; the savepoint has rolled back partial
        # chunk rows before the stable safe error code is recorded.
        code = "chunk_persistence_failed"
    else:
        return IndexingResult(
            "indexed", claim.document_id, claim.pipeline_version, chunks_created=created
        )

    failed = fail_job(db, job_id=claim.job_id, claim_token=claim.claim_token, error_code=code)
    return IndexingResult(
        "failed" if failed else "stale_claim",
        claim.document_id,
        claim.pipeline_version,
        error_code=code if failed else None,
    )


def _persist_chunks(
    db: Session,
    document_id: UUID,
    pipeline_version: str,
    generated: list[ChunkData],
) -> int:
    existing = db.scalars(
        select(DocumentChunk)
        .where(
            DocumentChunk.document_id == document_id,
            DocumentChunk.pipeline_version == pipeline_version,
        )
        .options(selectinload(DocumentChunk.sources))
        .with_for_update()
    ).all()
    existing_by_id = {chunk.id: chunk for chunk in existing}
    generated_by_id = {chunk.id: chunk for chunk in generated}

    # Same pipeline versions are immutable. A partial subset is repairable;
    # extra or divergent rows indicate version reuse or corrupted persistence.
    if not set(existing_by_id).issubset(generated_by_id):
        raise ChunkVersionConflict
    for chunk_id, persisted in existing_by_id.items():
        expected = generated_by_id[chunk_id]
        if persisted.ordinal != expected.ordinal or persisted.text != expected.text:
            raise ChunkVersionConflict
        expected_sources = _source_signature(expected)
        persisted_sources = {
            (
                source.source_segment_id,
                source.ordinal,
                source.source_kind,
                source.source_index,
                source.page_number,
            )
            for source in persisted.sources
        }
        if not persisted_sources.issubset(expected_sources):
            raise ChunkVersionConflict

    created = 0
    for chunk in generated:
        persisted = existing_by_id.get(chunk.id)
        if persisted is None:
            persisted = DocumentChunk(
                id=chunk.id,
                document_id=document_id,
                pipeline_version=pipeline_version,
                ordinal=chunk.ordinal,
                text=chunk.text,
            )
            db.add(persisted)
            created += 1
        persisted_source_signatures = {
            (
                source.source_segment_id,
                source.ordinal,
                source.source_kind,
                source.source_index,
                source.page_number,
            )
            for source in persisted.sources
        }
        for index, source in enumerate(chunk.sources):
            signature = (
                source.segment_id,
                index,
                source.source_kind,
                source.source_index,
                source.page_number,
            )
            if signature not in persisted_source_signatures:
                persisted.sources.append(
                    DocumentChunkSource(
                        document_id=document_id,
                        source_segment_id=source.segment_id,
                        ordinal=index,
                        source_kind=source.source_kind,
                        source_index=source.source_index,
                        page_number=source.page_number,
                    )
                )
    db.flush()
    return created


def _source_signature(chunk: ChunkData) -> set[tuple[UUID, int, str, int, int | None]]:
    return {
        (source.segment_id, index, source.source_kind, source.source_index, source.page_number)
        for index, source in enumerate(chunk.sources)
    }


def ensure_document_chunks(
    db: Session,
    *,
    document_id: UUID,
    owner_id: UUID,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    max_attempts: int = 3,
    wait_timeout_seconds: float = 1.5,
) -> list[DocumentChunk]:
    """Ensure relational chunks exist for one authorized completed document.

    Strictly scoped to (document_id, owner_id, pipeline_version). Performs only
    relational chunking in SQL without calling embedding providers or vector
    stores. Handles concurrent requests and transient failed-job recovery safely.
    """
    document = db.scalar(
        select(Document).where(Document.id == document_id, Document.user_id == owner_id)
    )
    if document is None or document.processing_status != "completed":
        return []

    def _load_chunks() -> list[DocumentChunk]:
        return (
            db.scalars(
                select(DocumentChunk)
                .where(
                    DocumentChunk.document_id == document_id,
                    DocumentChunk.pipeline_version == pipeline_version,
                )
                .order_by(DocumentChunk.ordinal)
            )
            .all()
        )

    chunks = _load_chunks()
    if chunks:
        return chunks

    # Check latest job state for this specific document & pipeline version
    latest_job = db.scalar(
        select(DocumentIndexingJob)
        .where(
            DocumentIndexingJob.document_id == document_id,
            DocumentIndexingJob.pipeline_version == pipeline_version,
        )
        .order_by(DocumentIndexingJob.created_at.desc(), DocumentIndexingJob.id.desc())
        .limit(1)
    )

    if latest_job is None:
        try:
            enqueue_indexing_job(db, document_id=document_id, pipeline_version=pipeline_version)
            db.commit()
        except IntegrityError:
            # Another concurrent request enqueued the active job first.
            db.rollback()
    elif (
        latest_job.status == "failed"
        and latest_job.attempt_count < max_attempts
        and latest_job.last_error != "empty_extracted_text"
    ):
        retry_failed_job(db, job_id=latest_job.id, max_attempts=max_attempts)
        db.commit()

    claim = claim_document_job(
        db,
        document_id=document_id,
        owner_id=owner_id,
        pipeline_version=pipeline_version,
        max_attempts=max_attempts,
    )
    if claim is not None:
        # Commit claim before executing chunking so processing status is durable
        # and row lock on document_indexing_jobs is released cleanly.
        db.commit()
        index_claimed_job(db, claim)
        db.commit()
        return _load_chunks()

    # Another worker or concurrent request may already own the active claim.
    deadline = time.monotonic() + max(0.0, wait_timeout_seconds)
    while time.monotonic() < deadline:
        db.expire_all()
        chunks = _load_chunks()
        if chunks:
            return chunks
        doc_exists = db.scalar(
            select(Document.id).where(Document.id == document_id, Document.user_id == owner_id)
        )
        if doc_exists is None:
            return []
        active_processing = db.scalar(
            select(DocumentIndexingJob.id).where(
                DocumentIndexingJob.document_id == document_id,
                DocumentIndexingJob.pipeline_version == pipeline_version,
                DocumentIndexingJob.status == "processing",
            )
        )
        if active_processing is None:
            break
        time.sleep(0.05)

    return _load_chunks()


def _ensure_sqlite_outer_transaction(db: Session) -> None:
    """Avoid legacy sqlite3 SAVEPOINT release committing the caller's work."""

    connection = db.connection()
    if connection.dialect.name != "sqlite":
        return
    driver_connection = connection.connection.driver_connection
    if not driver_connection.in_transaction:
        connection.exec_driver_sql("BEGIN")
