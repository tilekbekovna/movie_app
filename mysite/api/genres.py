from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import Genre
from mysite.database.schema import GenreCreate, GenreRead, GenreUpdate

router = APIRouter(prefix="/genres", tags=["Genres"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=GenreRead)
def create_genre(data: GenreCreate, db: Session = Depends(get_db)):
    genre = Genre(**data.dict())
    db.add(genre)
    db.commit()
    db.refresh(genre)
    return genre


@router.get("/", response_model=list[GenreRead])
def get_genres(db: Session = Depends(get_db)):
    return db.query(Genre).all()


@router.put("/{genre_id}", response_model=GenreRead)
def update_genre(genre_id: int, data: GenreUpdate, db: Session = Depends(get_db)):
    genre = db.query(Genre).filter(Genre.id == genre_id).first()

    if not genre:
        raise HTTPException(404, "Genre not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(genre, key, value)

    db.commit()
    db.refresh(genre)

    return genre


@router.delete("/{genre_id}")
def delete_genre(genre_id: int, db: Session = Depends(get_db)):
    genre = db.query(Genre).filter(Genre.id == genre_id).first()

    if not genre:
        raise HTTPException(404, "Genre not found")

    db.delete(genre)
    db.commit()

    return {"message": "Genre deleted"}