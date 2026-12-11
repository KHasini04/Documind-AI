"""Dense indexing of persisted chunks; the caller owns the SQL transaction."""

import math
from collections.abc import Callable
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.config import Settings, get_settings
from app.models import Document, DocumentChunk, DocumentIndexingJob, User
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.gemini import GeminiEmbeddingProvider
from app.modules.rag.indexing_jobs import JobClaim, complete_job, fail_job
from app.modules.rag.orchestration import IndexingResult
from app.modules.rag.providers import EmbeddingProvider
from app.modules.rag.vector_store import VectorRecord, VectorSource, VectorStore


def _embed_and_upsert_batches(
    chunks: list[DocumentChunk],
    *,
    document_id: UUID,
    owner_id: UUID,
    pipeline_version: str,
    config: Settings,
    provider: EmbeddingProvider | None = None,
    store: VectorStore | None = None,
    before_upsert: Callable[[], bool] | None = None,
) -> tuple[int, int, str | None, str | None]:
    """Embed only chunks missing from ChromaDB and upsert them cleanly.

    Returns ``(processed_count, newly_embedded_count, status_override, error_code)``.
    """
    active_store = store if store is not None else ChromaVectorStore(config)
    if hasattr(active_store, "initialize"):
        active_store.initialize()

    existing_ids: set[str] = set()
    if hasattr(active_store, "get_existing_chunk_ids"):
        try:
            existing_ids = active_store.get_existing_chunk_ids(
                [chunk.id for chunk in chunks],
                owner_id=owner_id,
                document_id=document_id,
                pipeline_version=pipeline_version,
            )
        except Exception:
            existing_ids = set()

    chunks_to_embed = [chunk for chunk in chunks if chunk.id not in existing_ids]
    if not chunks_to_embed:
        return len(chunks), 0, None, None

    try:
        active_provider = provider if provider is not None else GeminiEmbeddingProvider(config)
        embeddings = active_provider.embed_documents([chunk.text for chunk in chunks_to_embed])
    except Exception:
        return 0, 0, "failed", "embedding_failed"

    try:
        if len(embeddings) != len(chunks_to_embed):
            raise ValueError
        for vector in embeddings:
            if len(vector) != config.embedding_dimensions or any(
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                for value in vector
            ):
                raise ValueError
    except (TypeError, ValueError, OverflowError):
        return 0, 0, "failed", "invalid_embedding_response"

    if before_upsert is not None and not before_upsert():
        return 0, 0, "stale_claim", None

    records = [
        VectorRecord(
            chunk.id,
            document_id,
            owner_id,
            pipeline_version,
            chunk.text,
            vector,
            tuple(
                VectorSource(s.source_segment_id, s.source_kind, s.source_index, s.page_number)
                for s in chunk.sources
            ),
        )
        for chunk, vector in zip(chunks_to_embed, embeddings, strict=True)
    ]
    try:
        active_store.upsert(records)
    except Exception:
        return 0, 0, "failed", "vector_storage_failed"
    return len(chunks), len(chunks_to_embed), None, None


def ensure_document_dense_vectors(
    db: Session,
    *,
    document_id: UUID,
    owner_id: UUID,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    provider: EmbeddingProvider | None = None,
    store: VectorStore | None = None,
    settings: Settings | None = None,
) -> int:
    """Ensure missing dense vectors exist in ChromaDB for one authorized document.

    Skips chunks whose IDs already exist in the vector store so existing
    embeddings are never unnecessarily regenerated. Read-only on SQL.
    """
    config = settings or get_settings()
    authorized_doc_id = db.scalar(
        select(Document.id)
        .join(User, User.id == Document.user_id)
        .where(
            Document.id == document_id,
            Document.user_id == owner_id,
            User.is_active.is_(True),
            Document.processing_status == "completed",
        )
    )
    if authorized_doc_id is None:
        return 0

    batch_size = min(config.embedding_batch_size, config.chroma_upsert_batch_size)
    last_ordinal = -1
    embedded_count = 0
    active_store = store
    while True:
        chunks = db.scalars(
            select(DocumentChunk)
            .where(
                DocumentChunk.document_id == document_id,
                DocumentChunk.pipeline_version == pipeline_version,
                DocumentChunk.ordinal > last_ordinal,
            )
            .order_by(DocumentChunk.ordinal)
            .limit(batch_size)
            .options(selectinload(DocumentChunk.sources))
        ).all()
        if not chunks:
            break
        if any(not chunk.sources or not chunk.text.strip() for chunk in chunks):
            raise RuntimeError("invalid_persisted_chunk")

        if active_store is None:
            active_store = ChromaVectorStore(config)

        _, newly_embedded, status_override, error_code = _embed_and_upsert_batches(
            chunks,
            document_id=document_id,
            owner_id=owner_id,
            pipeline_version=pipeline_version,
            config=config,
            provider=provider,
            store=active_store,
        )
        if status_override is not None:
            raise RuntimeError(error_code or status_override)
        embedded_count += newly_embedded
        last_ordinal = chunks[-1].ordinal

    return embedded_count


def index_dense_job(
    db: Session,
    claim: JobClaim,
    *,
    owner_id: UUID,
    provider: EmbeddingProvider | None = None,
    store: VectorStore | None = None,
    settings: Settings | None = None,
) -> IndexingResult:
    """Embed persisted chunks in bounded pages, then complete the active claim.

    Commit the claim before calling with a fresh transaction. Commit the returned
    result afterward. No commit/rollback occurs here. PostgreSQL document/job
    locks serialize deletion and claim recovery until the caller ends its
    transaction. External writes cannot be rolled back; retry the same IDs.
    SQLite is suitable for sequential tests only, not concurrent workers.
    """
    config = settings or get_settings()

    def result(status, code=None):
        return IndexingResult(status, claim.document_id, claim.pipeline_version, error_code=code)

    document = db.scalar(
        select(Document)
        .where(Document.id == claim.document_id, Document.user_id == owner_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    if document is None:
        return result("document_missing")
    job_filter = (
        DocumentIndexingJob.id == claim.job_id,
        DocumentIndexingJob.document_id == claim.document_id,
        DocumentIndexingJob.pipeline_version == claim.pipeline_version,
        DocumentIndexingJob.status == "processing",
        DocumentIndexingJob.claim_token == claim.claim_token,
    )
    if db.scalar(select(DocumentIndexingJob.id).where(*job_filter).with_for_update()) is None:
        return result("stale_claim")

    def failed(code):
        changed = fail_job(db, job_id=claim.job_id, claim_token=claim.claim_token, error_code=code)
        return result("failed" if changed else "stale_claim", code if changed else None)

    active_owner = db.scalar(select(User.id).where(User.id == owner_id, User.is_active.is_(True)))
    if active_owner is None or document.processing_status != "completed":
        return failed("document_not_ready")

    last_ordinal = -1
    count = 0
    batch_size = min(config.embedding_batch_size, config.chroma_upsert_batch_size)
    active_store = store
    while True:
        chunks = db.scalars(
            select(DocumentChunk)
            .where(
                DocumentChunk.document_id == document.id,
                DocumentChunk.pipeline_version == claim.pipeline_version,
                DocumentChunk.ordinal > last_ordinal,
            )
            .order_by(DocumentChunk.ordinal)
            .limit(batch_size)
            .options(selectinload(DocumentChunk.sources))
        ).all()
        if not chunks:
            break
        if any(not chunk.sources or not chunk.text.strip() for chunk in chunks):
            return failed("invalid_persisted_chunk")

        if active_store is None:
            active_store = ChromaVectorStore(config)

        processed, _, status_override, error_code = _embed_and_upsert_batches(
            chunks,
            document_id=document.id,
            owner_id=document.user_id,
            pipeline_version=claim.pipeline_version,
            config=config,
            provider=provider,
            store=active_store,
            before_upsert=lambda: db.scalar(select(DocumentIndexingJob.id).where(*job_filter))
            is not None,
        )
        if status_override == "stale_claim":
            return result("stale_claim")
        if status_override == "failed":
            return failed(error_code or "provider_error")

        count += processed
        last_ordinal = chunks[-1].ordinal
    if not count:
        return failed("empty_persisted_chunks")
    if not complete_job(db, job_id=claim.job_id, claim_token=claim.claim_token):
        return result("stale_claim")
    return result("indexed")
