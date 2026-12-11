"""Add claim leases and stale-job recovery support.

Revision ID: 0006_index_job_claim_leases
Revises: 0005_rag_chunk_persistence
Create Date: 2026-11-15
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0006_index_job_claim_leases"
down_revision: str | Sequence[str] | None = "0005_rag_chunk_persistence"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "document_indexing_jobs",
        sa.Column("claim_token", sa.Uuid(), nullable=True),
    )
    op.create_index(
        "uq_document_indexing_jobs_claim_token",
        "document_indexing_jobs",
        ["claim_token"],
        unique=True,
    )
    op.create_index(
        "ix_document_indexing_jobs_status_started",
        "document_indexing_jobs",
        ["status", "started_at"],
    )


def downgrade() -> None:
    op.drop_index("ix_document_indexing_jobs_status_started", table_name="document_indexing_jobs")
    op.drop_index("uq_document_indexing_jobs_claim_token", table_name="document_indexing_jobs")
    op.drop_column("document_indexing_jobs", "claim_token")
