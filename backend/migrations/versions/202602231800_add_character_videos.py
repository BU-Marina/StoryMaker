"""add character videos field

Revision ID: 202602231800
Revises: 202602231700
Create Date: 2026-02-23 18:00:00.000000
"""
from alembic import op
import sqlalchemy as sa


revision = "202602231800"
down_revision = "202602231700"
branch_labels = None
depends_on = None


def upgrade() -> None:
  op.add_column("characters", sa.Column("videos", sa.Text(), nullable=True))


def downgrade() -> None:
  op.drop_column("characters", "videos")

