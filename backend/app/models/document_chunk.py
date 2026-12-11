import re
from datetime import UTC, datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.document import Document, DocumentSegment


class DocumentChunk(Base):
    """Persisted retrieval chunk derived from one document's text segments."""

    __tablename__ = "document_chunks"
    __table_args__ = (
        UniqueConstraint(
            "document_id", "pipeline_version", "ordinal", name="uq_document_chunks_version_ordinal"
        ),
        UniqueConstraint("id", "document_id", name="uq_document_chunks_id_document"),
        CheckConstraint("ordinal >= 0", name="ck_document_chunks_ordinal"),
        CheckConstraint("length(text) > 0", name="ck_document_chunks_text_nonempty"),
        Index("ix_document_chunks_document_version", "document_id", "pipeline_version"),
    )

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    document_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False
    )
    pipeline_version: Mapped[str] = mapped_column(String(64), nullable=False)
    ordinal: Mapped[int] = mapped_column(Integer, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )

    document: Mapped["Document"] = relationship(back_populates="chunks")
    sources: Mapped[list["DocumentChunkSource"]] = relationship(
        back_populates="chunk",
        cascade="all, delete-orphan",
        order_by="DocumentChunkSource.ordinal",
    )


class DocumentChunkSource(Base):
    """Relational provenance reference for a source segment used by a chunk."""

    __tablename__ = "document_chunk_sources"
    __table_args__ = (
        ForeignKeyConstraint(
            ["chunk_id", "document_id"],
            ["document_chunks.id", "document_chunks.document_id"],
            ondelete="CASCADE",
            name="fk_document_chunk_sources_chunk_document",
        ),
        ForeignKeyConstraint(
            ["source_segment_id", "document_id"],
            ["document_text_segments.id", "document_text_segments.document_id"],
            ondelete="CASCADE",
            name="fk_document_chunk_sources_segment_document",
        ),
        UniqueConstraint("chunk_id", "document_id", "ordinal", name="uq_chunk_source_ordinal"),
        CheckConstraint("ordinal >= 0", name="ck_document_chunk_sources_ordinal"),
        CheckConstraint("source_index > 0", name="ck_document_chunk_sources_source_index"),
        CheckConstraint(
            "page_number IS NULL OR page_number > 0",
            name="ck_document_chunk_sources_page_number",
        ),
        Index("ix_document_chunk_sources_segment", "source_segment_id"),
    )

    chunk_id: Mapped[str] = mapped_column(String(64), primary_key=True)
    document_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    source_segment_id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    ordinal: Mapped[int] = mapped_column(Integer, nullable=False)
    source_kind: Mapped[str] = mapped_column(String(24), nullable=False)
    source_index: Mapped[int] = mapped_column(Integer, nullable=False)
    page_number: Mapped[int | None] = mapped_column(Integer)

    chunk: Mapped[DocumentChunk] = relationship(back_populates="sources")
    source_segment: Mapped["DocumentSegment"] = relationship(overlaps="chunk,sources")


class DocumentIndexingJob(Base):
    """Persistent indexing lifecycle record; execution is implemented separately."""

    __tablename__ = "document_indexing_jobs"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'processing', 'indexed', 'failed')",
            name="ck_document_indexing_jobs_status",
        ),
        CheckConstraint("attempt_count >= 0", name="ck_document_indexing_jobs_attempt_count"),
        Index(
            "uq_document_indexing_jobs_active",
            "document_id",
            "pipeline_version",
            unique=True,
            postgresql_where=text("status IN ('pending', 'processing')"),
            sqlite_where=text("status IN ('pending', 'processing')"),
        ),
        Index("ix_document_indexing_jobs_status_created", "status", "created_at"),
        Index("ix_document_indexing_jobs_status_started", "status", "started_at"),
        Index("uq_document_indexing_jobs_claim_token", "claim_token", unique=True),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid4)
    document_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False
    )
    pipeline_version: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="pending", server_default="pending"
    )
    attempt_count: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0, server_default="0"
    )
    # Store only an application-safe error code, never raw provider/exception text.
    last_error: Mapped[str | None] = mapped_column(String(64))
    claim_token: Mapped[UUID | None] = mapped_column(Uuid(as_uuid=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )

    document: Mapped["Document"] = relationship(back_populates="indexing_jobs")

    def start_attempt(self, now: datetime | None = None) -> None:
        if self.status != "pending":
            raise ValueError("Only pending indexing jobs can start an attempt")
        timestamp = now or datetime.now(UTC)
        self.status = "processing"
        self.attempt_count += 1
        self.started_at = timestamp
        self.completed_at = None
        self.last_error = None
        self.claim_token = uuid4()

    def mark_indexed(self, now: datetime | None = None) -> None:
        if self.status != "processing":
            raise ValueError("Only processing indexing jobs can be marked indexed")
        self.status = "indexed"
        self.completed_at = now or datetime.now(UTC)
        self.last_error = None
        self.claim_token = None

    def mark_failed(self, safe_error_code: str, now: datetime | None = None) -> None:
        if self.status != "processing":
            raise ValueError("Only processing indexing jobs can be marked failed")
        if not re.fullmatch(r"[a-z][a-z0-9_]{0,63}", safe_error_code):
            raise ValueError("last_error must be a safe error code of 1 to 64 characters")
        self.status = "failed"
        self.completed_at = now or datetime.now(UTC)
        self.last_error = safe_error_code
        self.claim_token = None

    def queue_retry(self) -> None:
        if self.status != "failed":
            raise ValueError("Only failed indexing jobs can be retried")
        self.status = "pending"
        self.started_at = None
        self.completed_at = None
        self.last_error = None
        self.claim_token = None
