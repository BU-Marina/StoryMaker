"""extend book, add storylines and chapters

Revision ID: 202602231700
Revises: 202602231600
Create Date: 2026-02-23 17:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = "202602231700"
down_revision = "202602231600"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Extend books table
    op.add_column("books", sa.Column("title_working", sa.String(200), nullable=True))
    op.add_column("books", sa.Column("genre", sa.String(255), nullable=True))
    op.add_column("books", sa.Column("subgenres", sa.String(500), nullable=True))
    op.add_column("books", sa.Column("target_audience", sa.String(100), nullable=True))
    op.add_column("books", sa.Column("synopsis", sa.Text(), nullable=True))
    op.add_column("books", sa.Column("synopsis_versions", sa.Text(), nullable=True))
    op.add_column("books", sa.Column("status", sa.String(50), nullable=True))
    op.add_column("books", sa.Column("start_date", sa.String(50), nullable=True))
    op.add_column("books", sa.Column("deadline", sa.String(50), nullable=True))
    op.add_column("books", sa.Column("completion_date", sa.String(50), nullable=True))
    op.add_column("books", sa.Column("cover", sa.String(500), nullable=True))
    op.add_column("books", sa.Column("author_notes", sa.Text(), nullable=True))
    op.alter_column(
        "books", "mood_palette",
        existing_type=sa.String(255),
        type_=sa.String(500),
        existing_nullable=True,
    )

    # Storylines table
    op.create_table(
        "storylines",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("book_id", sa.Integer(), sa.ForeignKey("books.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.String(300), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0"), nullable=False),
    )
    op.create_index("ix_storylines_id", "storylines", ["id"], unique=False)

    # Chapters table
    op.create_table(
        "chapters",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("book_id", sa.Integer(), sa.ForeignKey("books.id", ondelete="CASCADE"), nullable=False),
        sa.Column("title", sa.String(300), nullable=False),
        sa.Column("summary", sa.Text(), nullable=True),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0"), nullable=False),
    )
    op.create_index("ix_chapters_id", "chapters", ["id"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_chapters_id", table_name="chapters")
    op.drop_table("chapters")
    op.drop_index("ix_storylines_id", table_name="storylines")
    op.drop_table("storylines")
    op.alter_column(
        "books", "mood_palette",
        existing_type=sa.String(500),
        type_=sa.String(255),
        existing_nullable=True,
    )
    op.drop_column("books", "author_notes")
    op.drop_column("books", "cover")
    op.drop_column("books", "completion_date")
    op.drop_column("books", "deadline")
    op.drop_column("books", "start_date")
    op.drop_column("books", "status")
    op.drop_column("books", "synopsis_versions")
    op.drop_column("books", "synopsis")
    op.drop_column("books", "target_audience")
    op.drop_column("books", "subgenres")
    op.drop_column("books", "genre")
    op.drop_column("books", "title_working")
