from datetime import datetime

from sqlalchemy import String, Text, ForeignKey, DateTime, Integer, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


# Many-to-many: characters <-> books
character_books = Table(
    "character_books",
    Base.metadata,
    Column("character_id", ForeignKey("characters.id", ondelete="CASCADE"), primary_key=True),
    Column("book_id", ForeignKey("books.id", ondelete="CASCADE"), primary_key=True),
)

# Many-to-many: races <-> characters (famous representatives)
race_characters = Table(
    "race_characters",
    Base.metadata,
    Column("race_id", ForeignKey("races.id", ondelete="CASCADE"), primary_key=True),
    Column("character_id", ForeignKey("characters.id", ondelete="CASCADE"), primary_key=True),
)


class World(Base):
    __tablename__ = "worlds"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    aesthetic: Mapped[str | None] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    books: Mapped[list["Book"]] = relationship(back_populates="world", cascade="all, delete-orphan")
    magic_systems: Mapped[list["MagicSystem"]] = relationship(
        back_populates="world",
        cascade="all, delete-orphan",
    )
    timelines: Mapped[list["Timeline"]] = relationship(
        back_populates="world",
        cascade="all, delete-orphan",
    )
    races: Mapped[list["Race"]] = relationship(
        back_populates="home_world",
        cascade="all, delete-orphan",
    )


class Language(Base):
    __tablename__ = "languages"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

    races: Mapped[list["Race"]] = relationship(back_populates="language")


class Race(Base):
    __tablename__ = "races"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    origin: Mapped[str | None] = mapped_column(String(255))  # evolution, created by gods, mutation, migrants…
    appearance: Mapped[str | None] = mapped_column(Text)  # height, build, skin/coat, distinctive features
    physiology: Mapped[str | None] = mapped_column(Text)  # lifespan, diet, reproduction, vulnerabilities
    culture_traditions: Mapped[str | None] = mapped_column(Text)  # rituals, holidays, taboos, art, cuisine
    social_structure: Mapped[str | None] = mapped_column(Text)  # chiefs/kings/councils, caste system
    relations_with_other_races: Mapped[str | None] = mapped_column(Text)  # friendship, enmity, slavery, trade

    home_world_id: Mapped[int | None] = mapped_column(ForeignKey("worlds.id", ondelete="SET NULL"))
    home_location_id: Mapped[int | None] = mapped_column(ForeignKey("locations.id", ondelete="SET NULL"))
    language_id: Mapped[int | None] = mapped_column(ForeignKey("languages.id", ondelete="SET NULL"))

    home_world: Mapped["World | None"] = relationship(back_populates="races")
    home_location: Mapped["Location | None"] = relationship(back_populates="races")
    language: Mapped["Language | None"] = relationship(back_populates="races")
    characters: Mapped[list["Character"]] = relationship(
        "Character",
        secondary=race_characters,
        back_populates="races",
    )


class Storyline(Base):
    __tablename__ = "storylines"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(300), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    book: Mapped["Book"] = relationship(back_populates="storylines")


class Chapter(Base):
    __tablename__ = "chapters"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    summary: Mapped[str | None] = mapped_column(Text)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    book: Mapped["Book"] = relationship(back_populates="chapters")


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    # Titles
    title: Mapped[str] = mapped_column(String(200), nullable=False)  # final title
    title_working: Mapped[str | None] = mapped_column(String(200))
    # Genre & audience
    genre: Mapped[str | None] = mapped_column(String(255))
    subgenres: Mapped[str | None] = mapped_column(String(500))  # tags/list
    target_audience: Mapped[str | None] = mapped_column(String(100))  # YA, adult, children, etc.
    tagline: Mapped[str | None] = mapped_column(String(255))
    mood_palette: Mapped[str | None] = mapped_column(String(500))
    # Synopsis
    synopsis: Mapped[str | None] = mapped_column(Text)
    synopsis_versions: Mapped[str | None] = mapped_column(Text)  # several versions, free-form
    summary: Mapped[str | None] = mapped_column(Text)  # legacy/short
    # Status & dates
    status: Mapped[str | None] = mapped_column(String(50))  # draft / editing / completed / on pause
    start_date: Mapped[str | None] = mapped_column(String(50))
    deadline: Mapped[str | None] = mapped_column(String(50))
    completion_date: Mapped[str | None] = mapped_column(String(50))
    # Main world
    world_id: Mapped[int | None] = mapped_column(ForeignKey("worlds.id", ondelete="SET NULL"))
    # Cover & notes
    cover: Mapped[str | None] = mapped_column(String(500))  # image URL or path
    author_notes: Mapped[str | None] = mapped_column(Text)

    world: Mapped["World | None"] = relationship(back_populates="books")
    storylines: Mapped[list["Storyline"]] = relationship(
        back_populates="book", cascade="all, delete-orphan", order_by="Storyline.sort_order"
    )
    chapters: Mapped[list["Chapter"]] = relationship(
        back_populates="book", cascade="all, delete-orphan", order_by="Chapter.sort_order"
    )
    characters: Mapped[list["Character"]] = relationship(
        "Character",
        secondary=character_books,
        back_populates="books",
    )
    locations: Mapped[list["Location"]] = relationship(back_populates="book", cascade="all, delete-orphan")


class Character(Base):
    __tablename__ = "characters"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # ── Identity ──
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    first_name: Mapped[str | None] = mapped_column(String(150))
    nickname: Mapped[str | None] = mapped_column(String(150))
    full_name: Mapped[str | None] = mapped_column(String(255))
    abbreviations: Mapped[str | None] = mapped_column(String(255))
    abbreviations_note: Mapped[str | None] = mapped_column(Text)
    name_explanation: Mapped[str | None] = mapped_column(Text)
    gender: Mapped[str | None] = mapped_column(String(100))
    pronouns: Mapped[str | None] = mapped_column(String(100))

    # ── Age & Origin ──
    age: Mapped[str | None] = mapped_column(String(100))
    age_category: Mapped[str | None] = mapped_column(String(50))
    date_of_birth: Mapped[str | None] = mapped_column(String(150))
    zodiac_sign: Mapped[str | None] = mapped_column(String(100))
    epoch: Mapped[str | None] = mapped_column(String(200))

    # ── Type & Appearance ──
    type_race: Mapped[str | None] = mapped_column(String(200))
    species: Mapped[str | None] = mapped_column(String(150))
    role: Mapped[str | None] = mapped_column(String(150))
    aesthetic_tags: Mapped[str | None] = mapped_column(String(500))
    color_accent: Mapped[str | None] = mapped_column(String(32))
    pictures: Mapped[str | None] = mapped_column(Text)
    videos: Mapped[str | None] = mapped_column(Text)
    appearance: Mapped[str | None] = mapped_column(Text)

    # ── Personality ──
    personality: Mapped[str | None] = mapped_column(Text)
    character_traits: Mapped[str | None] = mapped_column(Text)
    strengths: Mapped[str | None] = mapped_column(Text)
    weaknesses: Mapped[str | None] = mapped_column(Text)
    fears_phobias: Mapped[str | None] = mapped_column(Text)
    beliefs_principles: Mapped[str | None] = mapped_column(Text)
    habits_gestures: Mapped[str | None] = mapped_column(Text)
    interests_hobbies: Mapped[str | None] = mapped_column(Text)

    # ── Life & Background ──
    biography: Mapped[str | None] = mapped_column(Text)
    geography: Mapped[str | None] = mapped_column(Text)
    occupation: Mapped[str | None] = mapped_column(Text)
    skills: Mapped[str | None] = mapped_column(Text)
    magical_abilities: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str | None] = mapped_column(String(100))

    # ── Character Arc ──
    character_arc: Mapped[str | None] = mapped_column(Text)
    starting_point: Mapped[str | None] = mapped_column(Text)
    end_point: Mapped[str | None] = mapped_column(Text)
    key_arc_turns: Mapped[str | None] = mapped_column(Text)

    # ── Connections (free-text) ──
    related_characters: Mapped[str | None] = mapped_column(Text)
    key_events: Mapped[str | None] = mapped_column(Text)
    scenes: Mapped[str | None] = mapped_column(Text)
    magic_notes: Mapped[str | None] = mapped_column(Text)
    spells: Mapped[str | None] = mapped_column(Text)
    items: Mapped[str | None] = mapped_column(Text)

    # ── Author workspace ──
    author_notes: Mapped[str | None] = mapped_column(Text)
    author_notes_tags: Mapped[str | None] = mapped_column(String(500))
    general_description: Mapped[str | None] = mapped_column(Text)

    # Legacy compat
    physical_description: Mapped[str | None] = mapped_column(Text)

    # Many-to-many with books
    books: Mapped[list["Book"]] = relationship(
        "Book",
        secondary=character_books,
        back_populates="characters",
    )
    races: Mapped[list["Race"]] = relationship(
        "Race",
        secondary=race_characters,
        back_populates="characters",
    )
    goals: Mapped[list["CharacterGoal"]] = relationship(
        back_populates="character",
        cascade="all, delete-orphan",
        order_by="CharacterGoal.sort_order",
    )
    outgoing_relationships: Mapped[list["Relationship"]] = relationship(
        foreign_keys="Relationship.source_character_id",
        back_populates="source_character",
        cascade="all, delete-orphan",
    )
    incoming_relationships: Mapped[list["Relationship"]] = relationship(
        foreign_keys="Relationship.target_character_id",
        back_populates="target_character",
        cascade="all, delete-orphan",
    )


class CharacterGoal(Base):
    __tablename__ = "character_goals"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    character_id: Mapped[int] = mapped_column(ForeignKey("characters.id", ondelete="CASCADE"), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    character: Mapped["Character"] = relationship(back_populates="goals")


class Location(Base):
    __tablename__ = "locations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    vibe: Mapped[str | None] = mapped_column(String(150))
    aesthetic_tags: Mapped[str | None] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text)
    color_accent: Mapped[str | None] = mapped_column(String(32))
    book_id: Mapped[int | None] = mapped_column(ForeignKey("books.id", ondelete="SET NULL"))

    book: Mapped["Book | None"] = relationship(back_populates="locations")
    races: Mapped[list["Race"]] = relationship(back_populates="home_location")


class MagicSystem(Base):
    __tablename__ = "magic_systems"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    aesthetic_tags: Mapped[str | None] = mapped_column(String(255))
    core_principles: Mapped[str | None] = mapped_column(Text)
    limitations: Mapped[str | None] = mapped_column(Text)
    cost: Mapped[str | None] = mapped_column(String(255))
    color_accent: Mapped[str | None] = mapped_column(String(32))

    world_id: Mapped[int | None] = mapped_column(ForeignKey("worlds.id", ondelete="SET NULL"))

    world: Mapped["World | None"] = relationship(back_populates="magic_systems")


class Timeline(Base):
    __tablename__ = "timelines"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    era: Mapped[str | None] = mapped_column(String(150))
    aesthetic_tags: Mapped[str | None] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text)

    world_id: Mapped[int | None] = mapped_column(ForeignKey("worlds.id", ondelete="SET NULL"))

    world: Mapped["World | None"] = relationship(back_populates="timelines")


class Relationship(Base):
    __tablename__ = "relationships"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    label: Mapped[str | None] = mapped_column(String(150))
    aesthetic_tags: Mapped[str | None] = mapped_column(String(255))
    intensity: Mapped[int | None] = mapped_column(Integer)
    notes: Mapped[str | None] = mapped_column(Text)

    source_character_id: Mapped[int] = mapped_column(ForeignKey("characters.id", ondelete="CASCADE"))
    target_character_id: Mapped[int] = mapped_column(ForeignKey("characters.id", ondelete="CASCADE"))

    source_character: Mapped["Character"] = relationship(
        foreign_keys=[source_character_id],
        back_populates="outgoing_relationships",
    )
    target_character: Mapped["Character"] = relationship(
        foreign_keys=[target_character_id],
        back_populates="incoming_relationships",
    )

