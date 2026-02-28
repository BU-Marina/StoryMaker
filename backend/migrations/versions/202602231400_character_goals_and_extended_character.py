"""Extend characters with new fields and add character_goals (goals and motives).

Revision ID: 202602231400
Revises: 202602231210
Create Date: 2025-02-23 14:00:00

"""
from alembic import op
import sqlalchemy as sa


revision = "202602231400"
down_revision = "202602231210"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add new columns to characters (keep existing: name, role, aesthetic_tags, description, color_accent, book_id)
    op.add_column("characters", sa.Column("first_name", sa.String(length=150), nullable=True))
    op.add_column("characters", sa.Column("nickname", sa.String(length=150), nullable=True))
    op.add_column("characters", sa.Column("full_name", sa.String(length=255), nullable=True))
    op.add_column("characters", sa.Column("abbreviations", sa.String(length=255), nullable=True))
    op.add_column("characters", sa.Column("name_explanation", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("pronouns", sa.String(length=100), nullable=True))
    op.add_column("characters", sa.Column("age", sa.String(length=100), nullable=True))
    op.add_column("characters", sa.Column("species", sa.String(length=150), nullable=True))
    op.add_column("characters", sa.Column("pictures", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("physical_description", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("personality", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("biography", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("geography", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("occupation", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("skills", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("related_characters", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("magical_abilities", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("status", sa.String(length=100), nullable=True))
    op.add_column("characters", sa.Column("author_notes", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("author_notes_tags", sa.String(length=255), nullable=True))
    op.add_column("characters", sa.Column("general_description", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("key_events", sa.Text(), nullable=True))

    op.create_table(
        "character_goals",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("character_id", sa.Integer(), sa.ForeignKey("characters.id", ondelete="CASCADE"), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default=sa.text("0")),
    )


def downgrade() -> None:
    op.drop_table("character_goals")

    op.drop_column("characters", "key_events")
    op.drop_column("characters", "general_description")
    op.drop_column("characters", "author_notes_tags")
    op.drop_column("characters", "author_notes")
    op.drop_column("characters", "status")
    op.drop_column("characters", "magical_abilities")
    op.drop_column("characters", "related_characters")
    op.drop_column("characters", "skills")
    op.drop_column("characters", "occupation")
    op.drop_column("characters", "geography")
    op.drop_column("characters", "biography")
    op.drop_column("characters", "personality")
    op.drop_column("characters", "physical_description")
    op.drop_column("characters", "pictures")
    op.drop_column("characters", "species")
    op.drop_column("characters", "age")
    op.drop_column("characters", "pronouns")
    op.drop_column("characters", "name_explanation")
    op.drop_column("characters", "abbreviations")
    op.drop_column("characters", "full_name")
    op.drop_column("characters", "nickname")
    op.drop_column("characters", "first_name")
