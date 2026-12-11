"""Shared relational candidate hydration; authorization is at the SQL snapshot."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Document, DocumentChunk, DocumentChunkSource, DocumentSegment, User


def load_retrieval_rows(
    db: Session,
    *,
    owner_id: UUID,
    document_id: UUID,
    pipeline_version: str,
    chunk_ids: set[str] | None = None,
):
    """Load fresh scalar text/provenance for an authorized document/version.

    None selects the full BM25 corpus; an empty ID set selects nothing.
    The caller handles SQL errors and owns the transaction.
    """
    statement = (
        select(
            DocumentChunk.id,
            DocumentChunk.text,
            DocumentChunk.ordinal,
            DocumentChunkSource.source_segment_id,
            DocumentChunkSource.source_kind,
            DocumentChunkSource.source_index,
            DocumentChunkSource.page_number,
        )
        .join(Document, Document.id == DocumentChunk.document_id)
        .join(User, User.id == Document.user_id)
        .join(
            DocumentChunkSource,
            (DocumentChunkSource.chunk_id == DocumentChunk.id)
            & (DocumentChunkSource.document_id == Document.id),
        )
        .join(
            DocumentSegment,
            (DocumentSegment.id == DocumentChunkSource.source_segment_id)
            & (DocumentSegment.document_id == Document.id),
        )
        .where(
            Document.id == document_id,
            Document.user_id == owner_id,
            User.is_active.is_(True),
            Document.processing_status == "completed",
            DocumentChunk.pipeline_version == pipeline_version,
        )
        .order_by(DocumentChunk.ordinal, DocumentChunk.id, DocumentChunkSource.ordinal)
    )
    if chunk_ids is not None:
        statement = statement.where(DocumentChunk.id.in_(chunk_ids))
    return db.execute(statement).all()
