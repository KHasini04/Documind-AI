"""Add password reset credentials, durable delivery requests and shared rate limits."""

import sqlalchemy as sa
from alembic import op

revision = "0007_password_reset"
down_revision = "0006_index_job_claim_leases"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "password_resets",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "user_id", sa.Uuid(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column("token_hash", sa.String(64), unique=True),
        sa.Column("status", sa.String(16), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()
        ),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("next_attempt_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("attempts", sa.Integer(), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True)),
        sa.Column("last_error", sa.String(32)),
        sa.CheckConstraint(
            "status IN ('pending','sent','failed','revoked','used')", name="ck_reset_status"
        ),
    )
    op.create_index("ix_password_resets_user", "password_resets", ["user_id"])
    op.create_index("ix_password_resets_delivery", "password_resets", ["status", "next_attempt_at"])
    op.create_table(
        "password_reset_rate_buckets",
        sa.Column("key", sa.String(64), primary_key=True),
        sa.Column("window", sa.Integer(), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
    )


def downgrade():
    op.drop_table("password_reset_rate_buckets")
    op.drop_table("password_resets")
