"""Drop unused encryption columns from storage_repositories.

Revision ID: 017_drop_encryption_columns
Revises: 016_repo_setting_archives
Create Date: 2026-12-26
"""
from __future__ import annotations

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "017_drop_encryption_columns"
down_revision: Union[str, None] = "016_repo_setting_archives"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("storage_repositories", "master_key_encrypted")
    op.drop_column("storage_repositories", "repo_manifest")


def downgrade() -> None:
    op.add_column(
        "storage_repositories",
        sa.Column("repo_manifest", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    )
    op.add_column(
        "storage_repositories",
        sa.Column("master_key_encrypted", sa.String(length=512), nullable=True),
    )
