"""Character–Book many-to-many: add character_books, migrate book_id, drop book_id.

Revision ID: 202602231500
Revises: 202602231400
Create Date: 2025-02-23 15:00:00

"""
from alembic import op
import sqlalchemy as sa


revision = "202602231500"
down_revision = "202602231400"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "character_books",
        sa.Column("character_id", sa.Integer(), sa.ForeignKey("characters.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("book_id", sa.Integer(), sa.ForeignKey("books.id", ondelete="CASCADE"), primary_key=True),
    )
    op.execute(
        sa.text(
            "INSERT INTO character_books (character_id, book_id) "
            "SELECT id, book_id FROM characters WHERE book_id IS NOT NULL"
        )
    )
    op.drop_column("characters", "book_id")


def downgrade() -> None:
    op.add_column(
        "characters",
        sa.Column("book_id", sa.Integer(), sa.ForeignKey("books.id", ondelete="SET NULL"), nullable=True),
    )
    op.drop_table("character_books")
