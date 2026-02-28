"""extend character fields v2

Revision ID: 202602231600
Revises: 202602231500
Create Date: 2026-02-23 16:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = "202602231600"
down_revision = "202602231500"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("characters", sa.Column("abbreviations_note", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("gender", sa.String(100), nullable=True))
    op.add_column("characters", sa.Column("age_category", sa.String(50), nullable=True))
    op.add_column("characters", sa.Column("date_of_birth", sa.String(150), nullable=True))
    op.add_column("characters", sa.Column("zodiac_sign", sa.String(100), nullable=True))
    op.add_column("characters", sa.Column("epoch", sa.String(200), nullable=True))
    op.add_column("characters", sa.Column("type_race", sa.String(200), nullable=True))
    op.add_column("characters", sa.Column("appearance", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("character_traits", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("strengths", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("weaknesses", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("fears_phobias", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("beliefs_principles", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("habits_gestures", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("interests_hobbies", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("character_arc", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("starting_point", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("end_point", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("key_arc_turns", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("scenes", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("magic_notes", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("spells", sa.Text(), nullable=True))
    op.add_column("characters", sa.Column("items", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("characters", "items")
    op.drop_column("characters", "spells")
    op.drop_column("characters", "magic_notes")
    op.drop_column("characters", "scenes")
    op.drop_column("characters", "key_arc_turns")
    op.drop_column("characters", "end_point")
    op.drop_column("characters", "starting_point")
    op.drop_column("characters", "character_arc")
    op.drop_column("characters", "interests_hobbies")
    op.drop_column("characters", "habits_gestures")
    op.drop_column("characters", "beliefs_principles")
    op.drop_column("characters", "fears_phobias")
    op.drop_column("characters", "weaknesses")
    op.drop_column("characters", "strengths")
    op.drop_column("characters", "character_traits")
    op.drop_column("characters", "appearance")
    op.drop_column("characters", "type_race")
    op.drop_column("characters", "epoch")
    op.drop_column("characters", "zodiac_sign")
    op.drop_column("characters", "date_of_birth")
    op.drop_column("characters", "age_category")
    op.drop_column("characters", "gender")
    op.drop_column("characters", "abbreviations_note")
