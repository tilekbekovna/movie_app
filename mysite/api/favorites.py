from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import Favorite
from mysite.database.schema import (
    FavoriteCreate,
    FavoriteRead
)

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=FavoriteRead)
def add_favorite(
        data: FavoriteCreate,
        db: Session = Depends(get_db)
):
    favorite = Favorite(**data.dict())

    db.add(favorite)
    db.commit()
    db.refresh(favorite)

    return favorite


@router.get("/", response_model=list[FavoriteRead])
def get_favorites(
        db: Session = Depends(get_db)
):
    return db.query(Favorite).all()


@router.delete("/{favorite_id}")
def delete_favorite(
        favorite_id: int,
        db: Session = Depends(get_db)
):
    favorite = db.query(Favorite).filter(
        Favorite.id == favorite_id
    ).first()

    db.delete(favorite)
    db.commit()

    return {"message": "Favorite deleted"}