from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.models import entities as models
from app.schemas import entities as schemas

router = APIRouter(prefix="/entities", tags=["entities"])


@router.get("/worlds", response_model=List[schemas.WorldRead])
def list_worlds(db: Session = Depends(get_db)):
    return db.query(models.World).order_by(models.World.created_at.desc()).all()


@router.post("/worlds", response_model=schemas.WorldRead, status_code=status.HTTP_201_CREATED)
def create_world(payload: schemas.WorldCreate, db: Session = Depends(get_db)):
    world = models.World(**payload.model_dump())
    db.add(world)
    db.commit()
    db.refresh(world)
    return world


@router.put("/worlds/{world_id}", response_model=schemas.WorldRead)
def update_world(world_id: int, payload: schemas.WorldUpdate, db: Session = Depends(get_db)):
    world = db.get(models.World, world_id)
    if world is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(world, field, value)
    db.add(world)
    db.commit()
    db.refresh(world)
    return world


@router.delete("/worlds/{world_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_world(world_id: int, db: Session = Depends(get_db)):
    world = db.get(models.World, world_id)
    if world is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    db.delete(world)
    db.commit()


def _book_to_read(book: models.Book) -> schemas.BookRead:
    return schemas.BookRead(
        id=book.id,
        title=book.title,
        title_working=book.title_working,
        genre=book.genre,
        subgenres=book.subgenres,
        target_audience=book.target_audience,
        tagline=book.tagline,
        mood_palette=book.mood_palette,
        synopsis=book.synopsis,
        synopsis_versions=book.synopsis_versions,
        summary=book.summary,
        status=book.status,
        start_date=book.start_date,
        deadline=book.deadline,
        completion_date=book.completion_date,
        world_id=book.world_id,
        cover=book.cover,
        author_notes=book.author_notes,
        storylines=[schemas.StorylineRead.model_validate(s) for s in (book.storylines or [])],
        chapters=[schemas.ChapterRead.model_validate(c) for c in (book.chapters or [])],
        character_ids=[c.id for c in (book.characters or [])],
    )


@router.get("/books", response_model=List[schemas.BookRead])
def list_books(db: Session = Depends(get_db)):
    books = (
        db.query(models.Book)
        .options(
            joinedload(models.Book.storylines),
            joinedload(models.Book.chapters),
            joinedload(models.Book.characters),
        )
        .order_by(models.Book.id.desc())
        .all()
    )
    return [_book_to_read(b) for b in books]


@router.post("/books", response_model=schemas.BookRead, status_code=status.HTTP_201_CREATED)
def create_book(payload: schemas.BookCreate, db: Session = Depends(get_db)):
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    data = payload.model_dump()
    book = models.Book(**data)
    db.add(book)
    db.commit()
    db.refresh(book)
    book = (
        db.query(models.Book)
        .options(
            joinedload(models.Book.storylines),
            joinedload(models.Book.chapters),
            joinedload(models.Book.characters),
        )
        .filter(models.Book.id == book.id)
        .first()
    )
    return _book_to_read(book)


@router.put("/books/{book_id}", response_model=schemas.BookRead)
def update_book(book_id: int, payload: schemas.BookUpdate, db: Session = Depends(get_db)):
    book = (
        db.query(models.Book)
        .options(
            joinedload(models.Book.storylines),
            joinedload(models.Book.chapters),
            joinedload(models.Book.characters),
        )
        .filter(models.Book.id == book_id)
        .first()
    )
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(book, field, value)
    db.add(book)
    db.commit()
    db.refresh(book)
    return _book_to_read(book)


@router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    db.delete(book)
    db.commit()


@router.get("/languages", response_model=List[schemas.LanguageRead])
def list_languages(db: Session = Depends(get_db)):
    return db.query(models.Language).order_by(models.Language.name.asc()).all()


@router.post("/languages", response_model=schemas.LanguageRead, status_code=status.HTTP_201_CREATED)
def create_language(payload: schemas.LanguageCreate, db: Session = Depends(get_db)):
    language = models.Language(**payload.model_dump())
    db.add(language)
    db.commit()
    db.refresh(language)
    return language


@router.put("/languages/{language_id}", response_model=schemas.LanguageRead)
def update_language(language_id: int, payload: schemas.LanguageUpdate, db: Session = Depends(get_db)):
    language = db.get(models.Language, language_id)
    if language is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Language not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(language, field, value)
    db.add(language)
    db.commit()
    db.refresh(language)
    return language


@router.delete("/languages/{language_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_language(language_id: int, db: Session = Depends(get_db)):
    language = db.get(models.Language, language_id)
    if language is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Language not found")
    db.delete(language)
    db.commit()


# ─── Storylines (nested under Book) ───
@router.get("/books/{book_id}/storylines", response_model=List[schemas.StorylineRead])
def list_storylines(book_id: int, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db.query(models.Storyline).filter(models.Storyline.book_id == book_id).order_by(models.Storyline.sort_order, models.Storyline.id).all()


@router.post("/books/{book_id}/storylines", response_model=schemas.StorylineRead, status_code=status.HTTP_201_CREATED)
def create_storyline(book_id: int, payload: schemas.StorylineCreate, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    storyline = models.Storyline(book_id=book_id, **payload.model_dump())
    db.add(storyline)
    db.commit()
    db.refresh(storyline)
    return storyline


@router.put("/books/{book_id}/storylines/{storyline_id}", response_model=schemas.StorylineRead)
def update_storyline(book_id: int, storyline_id: int, payload: schemas.StorylineUpdate, db: Session = Depends(get_db)):
    storyline = db.query(models.Storyline).filter(
        models.Storyline.id == storyline_id, models.Storyline.book_id == book_id
    ).first()
    if storyline is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storyline not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(storyline, field, value)
    db.add(storyline)
    db.commit()
    db.refresh(storyline)
    return storyline


@router.delete("/books/{book_id}/storylines/{storyline_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_storyline(book_id: int, storyline_id: int, db: Session = Depends(get_db)):
    storyline = db.query(models.Storyline).filter(
        models.Storyline.id == storyline_id, models.Storyline.book_id == book_id
    ).first()
    if storyline is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storyline not found")
    db.delete(storyline)
    db.commit()


# ─── Chapters (nested under Book) ───
@router.get("/books/{book_id}/chapters", response_model=List[schemas.ChapterRead])
def list_chapters(book_id: int, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return db.query(models.Chapter).filter(models.Chapter.book_id == book_id).order_by(models.Chapter.sort_order, models.Chapter.id).all()


@router.post("/books/{book_id}/chapters", response_model=schemas.ChapterRead, status_code=status.HTTP_201_CREATED)
def create_chapter(book_id: int, payload: schemas.ChapterCreate, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    chapter = models.Chapter(book_id=book_id, **payload.model_dump())
    db.add(chapter)
    db.commit()
    db.refresh(chapter)
    return chapter


@router.put("/books/{book_id}/chapters/{chapter_id}", response_model=schemas.ChapterRead)
def update_chapter(book_id: int, chapter_id: int, payload: schemas.ChapterUpdate, db: Session = Depends(get_db)):
    chapter = db.query(models.Chapter).filter(
        models.Chapter.id == chapter_id, models.Chapter.book_id == book_id
    ).first()
    if chapter is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chapter not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(chapter, field, value)
    db.add(chapter)
    db.commit()
    db.refresh(chapter)
    return chapter


@router.delete("/books/{book_id}/chapters/{chapter_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chapter(book_id: int, chapter_id: int, db: Session = Depends(get_db)):
    chapter = db.query(models.Chapter).filter(
        models.Chapter.id == chapter_id, models.Chapter.book_id == book_id
    ).first()
    if chapter is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chapter not found")
    db.delete(chapter)
    db.commit()


def _character_to_read(character):
    return schemas.CharacterRead.model_validate(character).model_copy(
        update={"book_ids": [b.id for b in character.books]}
    )


def _race_to_read(race: models.Race) -> schemas.RaceRead:
    return schemas.RaceRead(
        id=race.id,
        name=race.name,
        description=race.description,
        origin=race.origin,
        appearance=race.appearance,
        physiology=race.physiology,
        culture_traditions=race.culture_traditions,
        social_structure=race.social_structure,
        relations_with_other_races=race.relations_with_other_races,
        home_world_id=race.home_world_id,
        home_location_id=race.home_location_id,
        language_id=race.language_id,
        character_ids=[c.id for c in (race.characters or [])],
    )


@router.get("/characters", response_model=List[schemas.CharacterRead])
def list_characters(db: Session = Depends(get_db)):
    characters = db.query(models.Character).options(joinedload(models.Character.books)).all()
    return [_character_to_read(c) for c in characters]


@router.post("/characters", response_model=schemas.CharacterRead, status_code=status.HTTP_201_CREATED)
def create_character(payload: schemas.CharacterCreate, db: Session = Depends(get_db)):
    data = payload.model_dump()
    book_ids = data.pop("book_ids", [])
    character = models.Character(**data)
    db.add(character)
    db.commit()
    db.refresh(character)
    if book_ids:
        books = [db.get(models.Book, bid) for bid in book_ids]
        character.books = [b for b in books if b is not None]
        db.add(character)
        db.commit()
        db.refresh(character)
    return _character_to_read(character)


@router.put("/characters/{character_id}", response_model=schemas.CharacterRead)
def update_character(character_id: int, payload: schemas.CharacterUpdate, db: Session = Depends(get_db)):
    character = db.query(models.Character).options(joinedload(models.Character.books)).get(character_id)
    if character is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Character not found")
    data = payload.model_dump(exclude_unset=True)
    book_ids = data.pop("book_ids", None)
    for field, value in data.items():
        setattr(character, field, value)
    if book_ids is not None:
        books = [db.get(models.Book, bid) for bid in book_ids]
        character.books = [b for b in books if b is not None]
    db.add(character)
    db.commit()
    db.refresh(character)
    return _character_to_read(character)


@router.delete("/characters/{character_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_character(character_id: int, db: Session = Depends(get_db)):
    character = db.get(models.Character, character_id)
    if character is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Character not found")
    db.delete(character)
    db.commit()


@router.get("/characters/{character_id}/goals", response_model=List[schemas.CharacterGoalRead])
def list_character_goals(character_id: int, db: Session = Depends(get_db)):
    character = db.get(models.Character, character_id)
    if character is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Character not found")
    return character.goals


@router.post(
    "/characters/{character_id}/goals",
    response_model=schemas.CharacterGoalRead,
    status_code=status.HTTP_201_CREATED,
)
def add_character_goal(
    character_id: int,
    payload: schemas.CharacterGoalCreate,
    db: Session = Depends(get_db),
):
    character = db.get(models.Character, character_id)
    if character is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Character not found")
    next_order = max((g.sort_order for g in character.goals), default=-1) + 1
    goal = models.CharacterGoal(
        character_id=character_id,
        content=payload.content,
        sort_order=next_order,
    )
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


@router.delete(
    "/characters/{character_id}/goals/{goal_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_character_goal(
    character_id: int,
    goal_id: int,
    db: Session = Depends(get_db),
):
    goal = db.get(models.CharacterGoal, goal_id)
    if goal is None or goal.character_id != character_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
    db.delete(goal)
    db.commit()


@router.put(
    "/characters/{character_id}/goals/{goal_id}",
    response_model=schemas.CharacterGoalRead,
)
def update_character_goal(
    character_id: int,
    goal_id: int,
    payload: schemas.CharacterGoalUpdate,
    db: Session = Depends(get_db),
):
    goal = db.get(models.CharacterGoal, goal_id)
    if goal is None or goal.character_id != character_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
    if payload.content is not None:
        goal.content = payload.content
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


@router.get("/locations", response_model=List[schemas.LocationRead])
def list_locations(db: Session = Depends(get_db)):
    return db.query(models.Location).all()


@router.post("/locations", response_model=schemas.LocationRead, status_code=status.HTTP_201_CREATED)
def create_location(payload: schemas.LocationCreate, db: Session = Depends(get_db)):
    location = models.Location(**payload.model_dump())
    db.add(location)
    db.commit()
    db.refresh(location)
    return location


@router.put("/locations/{location_id}", response_model=schemas.LocationRead)
def update_location(location_id: int, payload: schemas.LocationUpdate, db: Session = Depends(get_db)):
    location = db.get(models.Location, location_id)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(location, field, value)
    db.add(location)
    db.commit()
    db.refresh(location)
    return location


@router.delete("/locations/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_location(location_id: int, db: Session = Depends(get_db)):
    location = db.get(models.Location, location_id)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Location not found")
    db.delete(location)
    db.commit()


@router.get("/races", response_model=List[schemas.RaceRead])
def list_races(db: Session = Depends(get_db)):
    races = (
        db.query(models.Race)
        .options(
            joinedload(models.Race.characters),
            joinedload(models.Race.home_world),
            joinedload(models.Race.home_location),
            joinedload(models.Race.language),
        )
        .order_by(models.Race.name.asc())
        .all()
    )
    return [_race_to_read(r) for r in races]


@router.post("/races", response_model=schemas.RaceRead, status_code=status.HTTP_201_CREATED)
def create_race(payload: schemas.RaceCreate, db: Session = Depends(get_db)):
    data = payload.model_dump()
    character_ids = data.pop("character_ids", []) or []
    race = models.Race(**data)
    db.add(race)
    db.commit()
    db.refresh(race)
    if character_ids:
        characters = [db.get(models.Character, cid) for cid in character_ids]
        race.characters = [c for c in characters if c is not None]
        db.add(race)
        db.commit()
        db.refresh(race)
    return _race_to_read(race)


@router.put("/races/{race_id}", response_model=schemas.RaceRead)
def update_race(race_id: int, payload: schemas.RaceUpdate, db: Session = Depends(get_db)):
    race = (
        db.query(models.Race)
        .options(joinedload(models.Race.characters))
        .filter(models.Race.id == race_id)
        .first()
    )
    if race is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Race not found")
    data = payload.model_dump(exclude_unset=True)
    character_ids = data.pop("character_ids", None)
    for field, value in data.items():
        setattr(race, field, value)
    if character_ids is not None:
        characters = [db.get(models.Character, cid) for cid in character_ids]
        race.characters = [c for c in characters if c is not None]
    db.add(race)
    db.commit()
    db.refresh(race)
    return _race_to_read(race)


@router.delete("/races/{race_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_race(race_id: int, db: Session = Depends(get_db)):
    race = db.get(models.Race, race_id)
    if race is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Race not found")
    db.delete(race)
    db.commit()


@router.get("/magic-systems", response_model=List[schemas.MagicSystemRead])
def list_magic_systems(db: Session = Depends(get_db)):
    return db.query(models.MagicSystem).all()


@router.post("/magic-systems", response_model=schemas.MagicSystemRead, status_code=status.HTTP_201_CREATED)
def create_magic_system(payload: schemas.MagicSystemCreate, db: Session = Depends(get_db)):
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    magic = models.MagicSystem(**payload.model_dump())
    db.add(magic)
    db.commit()
    db.refresh(magic)
    return magic


@router.put("/magic-systems/{magic_id}", response_model=schemas.MagicSystemRead)
def update_magic_system(magic_id: int, payload: schemas.MagicSystemUpdate, db: Session = Depends(get_db)):
    magic = db.get(models.MagicSystem, magic_id)
    if magic is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magic system not found")
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(magic, field, value)
    db.add(magic)
    db.commit()
    db.refresh(magic)
    return magic


@router.delete("/magic-systems/{magic_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_magic_system(magic_id: int, db: Session = Depends(get_db)):
    magic = db.get(models.MagicSystem, magic_id)
    if magic is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magic system not found")
    db.delete(magic)
    db.commit()


@router.get("/timelines", response_model=List[schemas.TimelineRead])
def list_timelines(db: Session = Depends(get_db)):
    return db.query(models.Timeline).all()


@router.post("/timelines", response_model=schemas.TimelineRead, status_code=status.HTTP_201_CREATED)
def create_timeline(payload: schemas.TimelineCreate, db: Session = Depends(get_db)):
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    timeline = models.Timeline(**payload.model_dump())
    db.add(timeline)
    db.commit()
    db.refresh(timeline)
    return timeline


@router.put("/timelines/{timeline_id}", response_model=schemas.TimelineRead)
def update_timeline(timeline_id: int, payload: schemas.TimelineUpdate, db: Session = Depends(get_db)):
    timeline = db.get(models.Timeline, timeline_id)
    if timeline is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Timeline not found")
    if payload.world_id is not None:
        world = db.get(models.World, payload.world_id)
        if world is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="World not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(timeline, field, value)
    db.add(timeline)
    db.commit()
    db.refresh(timeline)
    return timeline


@router.delete("/timelines/{timeline_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_timeline(timeline_id: int, db: Session = Depends(get_db)):
    timeline = db.get(models.Timeline, timeline_id)
    if timeline is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Timeline not found")
    db.delete(timeline)
    db.commit()


@router.get("/relationships", response_model=List[schemas.RelationshipRead])
def list_relationships(db: Session = Depends(get_db)):
    return db.query(models.Relationship).all()


@router.post("/relationships", response_model=schemas.RelationshipRead, status_code=status.HTTP_201_CREATED)
def create_relationship(payload: schemas.RelationshipCreate, db: Session = Depends(get_db)):
    for char_id in (payload.source_character_id, payload.target_character_id):
        if db.get(models.Character, char_id) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Character not found")
    rel = models.Relationship(**payload.model_dump())
    db.add(rel)
    db.commit()
    db.refresh(rel)
    return rel


@router.put("/relationships/{relationship_id}", response_model=schemas.RelationshipRead)
def update_relationship(relationship_id: int, payload: schemas.RelationshipUpdate, db: Session = Depends(get_db)):
    rel = db.get(models.Relationship, relationship_id)
    if rel is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Relationship not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(rel, field, value)
    db.add(rel)
    db.commit()
    db.refresh(rel)
    return rel


@router.delete("/relationships/{relationship_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_relationship(relationship_id: int, db: Session = Depends(get_db)):
    rel = db.get(models.Relationship, relationship_id)
    if rel is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Relationship not found")
    db.delete(rel)
    db.commit()

