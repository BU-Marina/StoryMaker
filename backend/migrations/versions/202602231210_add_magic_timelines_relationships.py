from alembic import op
import sqlalchemy as sa


revision = "202602231210"
down_revision = "202602231200"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "magic_systems",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("aesthetic_tags", sa.String(length=255)),
        sa.Column("core_principles", sa.Text()),
        sa.Column("limitations", sa.Text()),
        sa.Column("cost", sa.String(length=255)),
        sa.Column("color_accent", sa.String(length=32)),
        sa.Column("world_id", sa.Integer, sa.ForeignKey("worlds.id", ondelete="SET NULL")),
    )

    op.create_table(
        "timelines",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("era", sa.String(length=150)),
        sa.Column("aesthetic_tags", sa.String(length=255)),
        sa.Column("description", sa.Text()),
        sa.Column("world_id", sa.Integer, sa.ForeignKey("worlds.id", ondelete="SET NULL")),
    )

    op.create_table(
        "relationships",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("label", sa.String(length=150)),
        sa.Column("aesthetic_tags", sa.String(length=255)),
        sa.Column("intensity", sa.Integer),
        sa.Column("notes", sa.Text()),
        sa.Column("source_character_id", sa.Integer, sa.ForeignKey("characters.id", ondelete="CASCADE"), nullable=False),
        sa.Column("target_character_id", sa.Integer, sa.ForeignKey("characters.id", ondelete="CASCADE"), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("relationships")
    op.drop_table("timelines")
    op.drop_table("magic_systems")

