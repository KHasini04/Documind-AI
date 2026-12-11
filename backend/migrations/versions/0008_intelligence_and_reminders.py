"""Add extracted document intelligence items and scheduled reminders tables."""

import sqlalchemy as sa
from alembic import op

revision = "0008_intelligence_and_reminders"
down_revision = "0007_password_reset"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "extracted_items",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "user_id", sa.Uuid(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column(
            "document_id",
            sa.Uuid(),
            sa.ForeignKey("documents.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("item_type", sa.String(32), nullable=False),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("action_required", sa.Text(), nullable=True),
        sa.Column("entities", sa.JSON(), nullable=True),
        sa.Column("raw_date_str", sa.String(128), nullable=True),
        sa.Column("normalized_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "has_explicit_time",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
        sa.Column(
            "is_ambiguous",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
        sa.Column(
            "requires_confirmation",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
        sa.Column("ambiguity_reason", sa.String(255), nullable=True),
        sa.Column(
            "is_confirmed",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("true"),
        ),
        sa.Column("chunk_id", sa.String(64), nullable=True),
        sa.Column("page_number", sa.Integer(), nullable=True),
        sa.Column("supporting_quote", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.CheckConstraint(
            "item_type IN ('deadline', 'event', 'date', 'action_item', 'entity')",
            name="ck_extracted_items_type",
        ),
    )
    op.create_index("ix_extracted_items_user_id", "extracted_items", ["user_id"])
    op.create_index("ix_extracted_items_document_id", "extracted_items", ["document_id"])
    op.create_index(
        "ix_extracted_items_doc_type", "extracted_items", ["document_id", "item_type"]
    )
    op.create_index(
        "ix_extracted_items_user_date", "extracted_items", ["user_id", "normalized_date"]
    )

    op.create_table(
        "scheduled_reminders",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "user_id", sa.Uuid(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column(
            "document_id",
            sa.Uuid(),
            sa.ForeignKey("documents.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "extracted_item_id",
            sa.Uuid(),
            sa.ForeignKey("extracted_items.id", ondelete="CASCADE"),
            nullable=True,
        ),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("action_required", sa.Text(), nullable=True),
        sa.Column("due_date_utc", sa.DateTime(timezone=True), nullable=False),
        sa.Column("reminder_time_utc", sa.DateTime(timezone=True), nullable=False),
        sa.Column("lead_time_option", sa.String(32), nullable=False),
        sa.Column("timezone", sa.String(64), nullable=False),
        sa.Column(
            "delivery_status",
            sa.String(20),
            nullable=False,
            server_default="pending",
        ),
        sa.Column(
            "attempt_count",
            sa.Integer(),
            nullable=False,
            server_default="0",
        ),
        sa.Column(
            "max_attempts",
            sa.Integer(),
            nullable=False,
            server_default="3",
        ),
        sa.Column("next_retry_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("idempotency_key", sa.String(128), unique=True, nullable=False),
        sa.Column("claim_token", sa.String(64), nullable=True),
        sa.Column("claimed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("failure_reason", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.CheckConstraint(
            "delivery_status IN ('pending', 'claimed', 'sent', 'failed', 'cancelled', 'dismissed')",
            name="ck_scheduled_reminders_status",
        ),
    )
    op.create_index(
        "ix_scheduled_reminders_user", "scheduled_reminders", ["user_id", "delivery_status"]
    )
    op.create_index("ix_scheduled_reminders_doc", "scheduled_reminders", ["document_id"])
    op.create_index(
        "ix_scheduled_reminders_item", "scheduled_reminders", ["extracted_item_id"]
    )
    op.create_index(
        "ix_scheduled_reminders_scheduler",
        "scheduled_reminders",
        ["delivery_status", "reminder_time_utc", "next_retry_at"],
    )


def downgrade():
    op.drop_table("scheduled_reminders")
    op.drop_table("extracted_items")
