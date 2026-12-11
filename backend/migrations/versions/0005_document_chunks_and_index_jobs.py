"""Persist retrieval chunks, provenance, and indexing jobs.

Revision ID: 0005_rag_chunk_persistence
Revises: 0004_activity_events
Create Date: 2026-11-15
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0005_rag_chunk_persistence"
down_revision: str | Sequence[str] | None = "0004_activity_events"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # The composite FK below guarantees a chunk cannot reference a segment
    # belonging to another document. Add a candidate key without editing the
    # historical document-text migration.
    with op.batch_alter_table("document_text_segments") as batch_op:
        batch_op.create_unique_constraint(
            "uq_document_text_segments_id_document", ["id", "document_id"]
        )

    op.create_table(
        "document_chunks",
        sa.Column("id", sa.String(length=64), nullable=False),
        sa.Column("document_id", sa.Uuid(), nullable=False),
        sa.Column("pipeline_version", sa.String(length=64), nullable=False),
        sa.Column("ordinal", sa.Integer(), nullable=False),
        sa.Column("text", sa.Text(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.CheckConstraint("ordinal >= 0", name="ck_document_chunks_ordinal"),
        sa.CheckConstraint("length(text) > 0", name="ck_document_chunks_text_nonempty"),
        sa.ForeignKeyConstraint(["document_id"], ["documents.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("id", "document_id", name="uq_document_chunks_id_document"),
        sa.UniqueConstraint(
            "document_id", "pipeline_version", "ordinal", name="uq_document_chunks_version_ordinal"
        ),
    )
    op.create_index(
        "ix_document_chunks_document_version",
        "document_chunks",
        ["document_id", "pipeline_version"],
    )

    op.create_table(
        "document_chunk_sources",
        sa.Column("chunk_id", sa.String(length=64), nullable=False),
        sa.Column("document_id", sa.Uuid(), nullable=False),
        sa.Column("source_segment_id", sa.Uuid(), nullable=False),
        sa.Column("ordinal", sa.Integer(), nullable=False),
        sa.Column("source_kind", sa.String(length=24), nullable=False),
        sa.Column("source_index", sa.Integer(), nullable=False),
        sa.Column("page_number", sa.Integer(), nullable=True),
        sa.CheckConstraint("ordinal >= 0", name="ck_document_chunk_sources_ordinal"),
        sa.CheckConstraint("source_index > 0", name="ck_document_chunk_sources_source_index"),
        sa.CheckConstraint(
            "page_number IS NULL OR page_number > 0",
            name="ck_document_chunk_sources_page_number",
        ),
        sa.ForeignKeyConstraint(
            ["chunk_id", "document_id"],
            ["document_chunks.id", "document_chunks.document_id"],
            ondelete="CASCADE",
            name="fk_document_chunk_sources_chunk_document",
        ),
        sa.ForeignKeyConstraint(
            ["source_segment_id", "document_id"],
            ["document_text_segments.id", "document_text_segments.document_id"],
            ondelete="CASCADE",
            name="fk_document_chunk_sources_segment_document",
        ),
        sa.PrimaryKeyConstraint("chunk_id", "document_id", "source_segment_id"),
        sa.UniqueConstraint("chunk_id", "document_id", "ordinal", name="uq_chunk_source_ordinal"),
    )
    op.create_index(
        "ix_document_chunk_sources_segment", "document_chunk_sources", ["source_segment_id"]
    )

    op.create_table(
        "document_indexing_jobs",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("document_id", sa.Uuid(), nullable=False),
        sa.Column("pipeline_version", sa.String(length=64), nullable=False),
        sa.Column("status", sa.String(length=20), server_default="pending", nullable=False),
        sa.Column("attempt_count", sa.Integer(), server_default="0", nullable=False),
        sa.Column("last_error", sa.String(length=64), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'processing', 'indexed', 'failed')",
            name="ck_document_indexing_jobs_status",
        ),
        sa.CheckConstraint("attempt_count >= 0", name="ck_document_indexing_jobs_attempt_count"),
        sa.ForeignKeyConstraint(["document_id"], ["documents.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    active_predicate = sa.text("status IN ('pending', 'processing')")
    op.create_index(
        "uq_document_indexing_jobs_active",
        "document_indexing_jobs",
        ["document_id", "pipeline_version"],
        unique=True,
        postgresql_where=active_predicate,
        sqlite_where=active_predicate,
    )
    op.create_index(
        "ix_document_indexing_jobs_status_created",
        "document_indexing_jobs",
        ["status", "created_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_document_indexing_jobs_status_created", table_name="document_indexing_jobs")
    op.drop_index("uq_document_indexing_jobs_active", table_name="document_indexing_jobs")
    op.drop_table("document_indexing_jobs")
    op.drop_index("ix_document_chunk_sources_segment", table_name="document_chunk_sources")
    op.drop_table("document_chunk_sources")
    op.drop_index("ix_document_chunks_document_version", table_name="document_chunks")
    op.drop_table("document_chunks")
    with op.batch_alter_table("document_text_segments") as batch_op:
        batch_op.drop_constraint("uq_document_text_segments_id_document", type_="unique")
