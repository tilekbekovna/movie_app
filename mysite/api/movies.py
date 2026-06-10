from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import Movie
from mysite.database.schema import (
    MovieCreate,
    MovieRead,
    MovieUpdate
)

router = APIRouter(
    prefix="/movies",
    tags=["Movies"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=MovieRead)
def create_movie(
        movie: MovieCreate,
        db: Session = Depends(get_db)
):
    new_movie = Movie(**movie.dict())

    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return new_movie


@router.get("/", response_model=list[MovieRead])
def get_movies(
        db: Session = Depends(get_db)
):
    return db.query(Movie).all()


@router.get("/{movie_id}", response_model=MovieRead)
def get_movie(
        movie_id: int,
        db: Session = Depends(get_db)
):
    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return movie


@router.put("/{movie_id}", response_model=MovieRead)
def update_movie(
        movie_id: int,
        movie_data: MovieUpdate,
        db: Session = Depends(get_db)
):
    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    for key, value in movie_data.dict(
            exclude_unset=True
    ).items():
        setattr(movie, key, value)

    db.commit()
    db.refresh(movie)

    return movie


@router.delete("/{movie_id}")
def delete_movie(
        movie_id: int,
        db: Session = Depends(get_db)
):
    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    db.delete(movie)
    db.commit()

    return {
        "message": "Movie deleted successfully"
    }