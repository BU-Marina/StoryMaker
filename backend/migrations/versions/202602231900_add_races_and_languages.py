"""add races and languages

Revision ID: 202602231900
Revises: 202602231800
Create Date: 2026-02-23 19:00:00.000000
"""
from alembic import op
import sqlalchemy as sa


revision = "202602231900"
down_revision = "202602231800"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "languages",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("name", sa.String(150), nullable=False, unique=True),
        sa.Column("description", sa.Text(), nullable=True),
    )
    op.create_index("ix_languages_id", "languages", ["id"], unique=False)

    op.create_table(
        "races",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("name", sa.String(200), nullable=False, unique=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("origin", sa.String(255), nullable=True),
        sa.Column("appearance", sa.Text(), nullable=True),
        sa.Column("physiology", sa.Text(), nullable=True),
        sa.Column("culture_traditions", sa.Text(), nullable=True),
        sa.Column("social_structure", sa.Text(), nullable=True),
        sa.Column("relations_with_other_races", sa.Text(), nullable=True),
        sa.Column("home_world_id", sa.Integer(), sa.ForeignKey("worlds.id", ondelete="SET NULL"), nullable=True),
        sa.Column("home_location_id", sa.Integer(), sa.ForeignKey("locations.id", ondelete="SET NULL"), nullable=True),
        sa.Column("language_id", sa.Integer(), sa.ForeignKey("languages.id", ondelete="SET NULL"), nullable=True),
    )
    op.create_index("ix_races_id", "races", ["id"], unique=False)

    op.create_table(
        "race_characters",
        sa.Column("race_id", sa.Integer(), sa.ForeignKey("races.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("character_id", sa.Integer(), sa.ForeignKey("characters.id", ondelete="CASCADE"), primary_key=True),
    )


def downgrade() -> None:
    op.drop_table("race_characters")
    op.drop_index("ix_races_id", table_name="races")
    op.drop_table("races")
    op.drop_index("ix_languages_id", table_name="languages")
    op.drop_table("languages")

