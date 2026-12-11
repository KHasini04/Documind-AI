"""Initial empty schema baseline.

Revision ID: 0001_foundation
Revises:
Create Date: 2026-11-11
"""

from collections.abc import Sequence

from alembic import op  # noqa: F401

revision: str = "0001_foundation"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Establish the migration baseline; domain tables arrive in later phases."""


def downgrade() -> None:
    """No schema objects are introduced by this baseline."""
