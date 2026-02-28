from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel


class WorldBase(BaseModel):
    name: str
    aesthetic: Optional[str] = None
    description: Optional[str] = None


class WorldCreate(WorldBase):
    pass


class WorldUpdate(BaseModel):
    name: Optional[str] = None
    aesthetic: Optional[str] = None
    description: Optional[str] = None


class WorldRead(WorldBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class LanguageBase(BaseModel):
    name: str
    description: Optional[str] = None


class LanguageCreate(LanguageBase):
    pass


class LanguageUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class LanguageRead(LanguageBase):
    id: int

    class Config:
        from_attributes = True


class RaceBase(BaseModel):
    name: str
    description: Optional[str] = None
    origin: Optional[str] = None
    appearance: Optional[str] = None
    physiology: Optional[str] = None
    culture_traditions: Optional[str] = None
    social_structure: Optional[str] = None
    relations_with_other_races: Optional[str] = None
    home_world_id: Optional[int] = None
    home_location_id: Optional[int] = None
    language_id: Optional[int] = None


class RaceCreate(RaceBase):
    character_ids: List[int] = []


class RaceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    origin: Optional[str] = None
    appearance: Optional[str] = None
    physiology: Optional[str] = None
    culture_traditions: Optional[str] = None
    social_structure: Optional[str] = None
    relations_with_other_races: Optional[str] = None
    home_world_id: Optional[int] = None
    home_location_id: Optional[int] = None
    language_id: Optional[int] = None
    character_ids: Optional[List[int]] = None


class RaceRead(RaceBase):
    id: int
    character_ids: List[int] = []

    class Config:
        from_attributes = True


# ─── Storyline (belongs to Book) ───
class StorylineBase(BaseModel):
    name: str
    description: Optional[str] = None
    sort_order: int = 0


class StorylineCreate(StorylineBase):
    pass


class StorylineUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    sort_order: Optional[int] = None


class StorylineRead(StorylineBase):
    id: int
    book_id: int

    class Config:
        from_attributes = True


# ─── Chapter (belongs to Book) ───
class ChapterBase(BaseModel):
    title: str
    summary: Optional[str] = None
    sort_order: int = 0


class ChapterCreate(ChapterBase):
    pass


class ChapterUpdate(BaseModel):
    title: Optional[str] = None
    summary: Optional[str] = None
    sort_order: Optional[int] = None


class ChapterRead(ChapterBase):
    id: int
    book_id: int

    class Config:
        from_attributes = True


# ─── Book ───
class BookBase(BaseModel):
    title: str
    title_working: Optional[str] = None
    genre: Optional[str] = None
    subgenres: Optional[str] = None
    target_audience: Optional[str] = None
    tagline: Optional[str] = None
    mood_palette: Optional[str] = None
    synopsis: Optional[str] = None
    synopsis_versions: Optional[str] = None
    summary: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[str] = None
    deadline: Optional[str] = None
    completion_date: Optional[str] = None
    world_id: Optional[int] = None
    cover: Optional[str] = None
    author_notes: Optional[str] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    title_working: Optional[str] = None
    genre: Optional[str] = None
    subgenres: Optional[str] = None
    target_audience: Optional[str] = None
    tagline: Optional[str] = None
    mood_palette: Optional[str] = None
    synopsis: Optional[str] = None
    synopsis_versions: Optional[str] = None
    summary: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[str] = None
    deadline: Optional[str] = None
    completion_date: Optional[str] = None
    world_id: Optional[int] = None
    cover: Optional[str] = None
    author_notes: Optional[str] = None


class BookRead(BookBase):
    id: int
    storylines: List["StorylineRead"] = []
    chapters: List["ChapterRead"] = []
    character_ids: List[int] = []

    class Config:
        from_attributes = True


_CHARACTER_OPTIONAL_FIELDS = [
    "first_name", "nickname", "full_name", "abbreviations", "abbreviations_note",
    "name_explanation", "gender", "pronouns",
    "age", "age_category", "date_of_birth", "zodiac_sign", "epoch",
    "type_race", "species", "role", "aesthetic_tags", "color_accent",
    "pictures", "videos", "appearance", "physical_description",
    "personality", "character_traits", "strengths", "weaknesses",
    "fears_phobias", "beliefs_principles", "habits_gestures", "interests_hobbies",
    "biography", "geography", "occupation", "skills", "magical_abilities", "status",
    "character_arc", "starting_point", "end_point", "key_arc_turns",
    "related_characters", "key_events", "scenes", "magic_notes", "spells", "items",
    "author_notes", "author_notes_tags", "general_description",
]


class CharacterBase(BaseModel):
    name: str
    first_name: Optional[str] = None
    nickname: Optional[str] = None
    full_name: Optional[str] = None
    abbreviations: Optional[str] = None
    abbreviations_note: Optional[str] = None
    name_explanation: Optional[str] = None
    gender: Optional[str] = None
    pronouns: Optional[str] = None

    age: Optional[str] = None
    age_category: Optional[str] = None
    date_of_birth: Optional[str] = None
    zodiac_sign: Optional[str] = None
    epoch: Optional[str] = None

    type_race: Optional[str] = None
    species: Optional[str] = None
    role: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    color_accent: Optional[str] = None
    pictures: Optional[str] = None
    videos: Optional[str] = None
    appearance: Optional[str] = None
    physical_description: Optional[str] = None

    personality: Optional[str] = None
    character_traits: Optional[str] = None
    strengths: Optional[str] = None
    weaknesses: Optional[str] = None
    fears_phobias: Optional[str] = None
    beliefs_principles: Optional[str] = None
    habits_gestures: Optional[str] = None
    interests_hobbies: Optional[str] = None

    biography: Optional[str] = None
    geography: Optional[str] = None
    occupation: Optional[str] = None
    skills: Optional[str] = None
    magical_abilities: Optional[str] = None
    status: Optional[str] = None

    character_arc: Optional[str] = None
    starting_point: Optional[str] = None
    end_point: Optional[str] = None
    key_arc_turns: Optional[str] = None

    related_characters: Optional[str] = None
    key_events: Optional[str] = None
    scenes: Optional[str] = None
    magic_notes: Optional[str] = None
    spells: Optional[str] = None
    items: Optional[str] = None

    author_notes: Optional[str] = None
    author_notes_tags: Optional[str] = None
    general_description: Optional[str] = None

    book_ids: List[int] = []


class CharacterCreate(CharacterBase):
    pass


class CharacterUpdate(BaseModel):
    name: Optional[str] = None
    first_name: Optional[str] = None
    nickname: Optional[str] = None
    full_name: Optional[str] = None
    abbreviations: Optional[str] = None
    abbreviations_note: Optional[str] = None
    name_explanation: Optional[str] = None
    gender: Optional[str] = None
    pronouns: Optional[str] = None

    age: Optional[str] = None
    age_category: Optional[str] = None
    date_of_birth: Optional[str] = None
    zodiac_sign: Optional[str] = None
    epoch: Optional[str] = None

    type_race: Optional[str] = None
    species: Optional[str] = None
    role: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    color_accent: Optional[str] = None
    pictures: Optional[str] = None
    videos: Optional[str] = None
    appearance: Optional[str] = None
    physical_description: Optional[str] = None

    personality: Optional[str] = None
    character_traits: Optional[str] = None
    strengths: Optional[str] = None
    weaknesses: Optional[str] = None
    fears_phobias: Optional[str] = None
    beliefs_principles: Optional[str] = None
    habits_gestures: Optional[str] = None
    interests_hobbies: Optional[str] = None

    biography: Optional[str] = None
    geography: Optional[str] = None
    occupation: Optional[str] = None
    skills: Optional[str] = None
    magical_abilities: Optional[str] = None
    status: Optional[str] = None

    character_arc: Optional[str] = None
    starting_point: Optional[str] = None
    end_point: Optional[str] = None
    key_arc_turns: Optional[str] = None

    related_characters: Optional[str] = None
    key_events: Optional[str] = None
    scenes: Optional[str] = None
    magic_notes: Optional[str] = None
    spells: Optional[str] = None
    items: Optional[str] = None

    author_notes: Optional[str] = None
    author_notes_tags: Optional[str] = None
    general_description: Optional[str] = None

    book_ids: Optional[List[int]] = None


class CharacterRead(CharacterBase):
    id: int
    goals: List["CharacterGoalRead"] = []

    class Config:
        from_attributes = True


class CharacterGoalBase(BaseModel):
    content: str


class CharacterGoalCreate(CharacterGoalBase):
    pass


class CharacterGoalUpdate(BaseModel):
    content: Optional[str] = None


class CharacterGoalRead(CharacterGoalBase):
    id: int
    character_id: int
    sort_order: int = 0

    class Config:
        from_attributes = True


class LocationBase(BaseModel):
    name: str
    vibe: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    description: Optional[str] = None
    color_accent: Optional[str] = None
    book_id: Optional[int] = None


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: Optional[str] = None
    vibe: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    description: Optional[str] = None
    color_accent: Optional[str] = None
    book_id: Optional[int] = None


class LocationRead(LocationBase):
    id: int

    class Config:
        from_attributes = True


class MagicSystemBase(BaseModel):
    name: str
    aesthetic_tags: Optional[str] = None
    core_principles: Optional[str] = None
    limitations: Optional[str] = None
    cost: Optional[str] = None
    color_accent: Optional[str] = None
    world_id: Optional[int] = None


class MagicSystemCreate(MagicSystemBase):
    pass


class MagicSystemUpdate(BaseModel):
    name: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    core_principles: Optional[str] = None
    limitations: Optional[str] = None
    cost: Optional[str] = None
    color_accent: Optional[str] = None
    world_id: Optional[int] = None


class MagicSystemRead(MagicSystemBase):
    id: int

    class Config:
        from_attributes = True


class TimelineBase(BaseModel):
    name: str
    era: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    description: Optional[str] = None
    world_id: Optional[int] = None


class TimelineCreate(TimelineBase):
    pass


class TimelineUpdate(BaseModel):
    name: Optional[str] = None
    era: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    description: Optional[str] = None
    world_id: Optional[int] = None


class TimelineRead(TimelineBase):
    id: int

    class Config:
        from_attributes = True


class RelationshipBase(BaseModel):
    label: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    intensity: Optional[int] = None
    notes: Optional[str] = None
    source_character_id: int
    target_character_id: int


class RelationshipCreate(RelationshipBase):
    pass


class RelationshipUpdate(BaseModel):
    label: Optional[str] = None
    aesthetic_tags: Optional[str] = None
    intensity: Optional[int] = None
    notes: Optional[str] = None


class RelationshipRead(RelationshipBase):
    id: int

    class Config:
        from_attributes = True


CharacterRead.model_rebuild()

