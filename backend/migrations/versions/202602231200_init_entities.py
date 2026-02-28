from alembic import op
import sqlalchemy as sa


revision = "202602231200"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "worlds",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False, unique=True),
        sa.Column("aesthetic", sa.String(length=200)),
        sa.Column("description", sa.Text()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )

    op.create_table(
        "books",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("tagline", sa.String(length=255)),
        sa.Column("mood_palette", sa.String(length=255)),
        sa.Column("summary", sa.Text()),
        sa.Column("world_id", sa.Integer, sa.ForeignKey("worlds.id", ondelete="SET NULL")),
    )

    op.create_table(
        "characters",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("role", sa.String(length=150)),
        sa.Column("aesthetic_tags", sa.String(length=255)),
        sa.Column("description", sa.Text()),
        sa.Column("color_accent", sa.String(length=32)),
        sa.Column("book_id", sa.Integer, sa.ForeignKey("books.id", ondelete="SET NULL")),
    )

    op.create_table(
        "locations",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("vibe", sa.String(length=150)),
        sa.Column("aesthetic_tags", sa.String(length=255)),
        sa.Column("description", sa.Text()),
        sa.Column("color_accent", sa.String(length=32)),
        sa.Column("book_id", sa.Integer, sa.ForeignKey("books.id", ondelete="SET NULL")),
    )


def downgrade() -> None:
    op.drop_table("locations")
    op.drop_table("characters")
    op.drop_table("books")
    op.drop_table("worlds")

