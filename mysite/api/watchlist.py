from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import WatchList
from mysite.database.schema import (
    WatchListCreate,
    WatchListRead
)

router = APIRouter(
    prefix="/watchlist",
    tags=["WatchLists"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=WatchListRead)
def add_watchlist(
        data: WatchListCreate,
        db: Session = Depends(get_db)
):
    watchlist = WatchList(**data.dict())

    db.add(watchlist)
    db.commit()
    db.refresh(watchlist)

    return watchlist


@router.get("/", response_model=list[WatchListRead])
def get_watchlist(
        db: Session = Depends(get_db)
):
    return db.query(WatchList).all()


@router.delete("/{watchlist_id}")
def delete_watchlist(
        watchlist_id: int,
        db: Session = Depends(get_db)
):
    watchlist = db.query(WatchList).filter(
        WatchList.id == watchlist_id
    ).first()

    db.delete(watchlist)
    db.commit()

    return {"message": "WatchList deleted"}