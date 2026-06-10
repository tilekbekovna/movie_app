from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import Actor
from mysite.database.schema import ActorCreate, ActorRead, ActorUpdate

router = APIRouter(prefix="/actors", tags=["Actors"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=ActorRead)
def create_actor(data: ActorCreate, db: Session = Depends(get_db)):
    actor = Actor(**data.dict())
    db.add(actor)
    db.commit()
    db.refresh(actor)
    return actor


@router.get("/", response_model=list[ActorRead])
def get_actors(db: Session = Depends(get_db)):
    return db.query(Actor).all()


@router.put("/{actor_id}", response_model=ActorRead)
def update_actor(actor_id: int, data: ActorUpdate, db: Session = Depends(get_db)):
    actor = db.query(Actor).filter(Actor.id == actor_id).first()

    if not actor:
        raise HTTPException(404, "Actor not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(actor, key, value)

    db.commit()
    db.refresh(actor)

    return actor


@router.delete("/{actor_id}")
def delete_actor(actor_id: int, db: Session = Depends(get_db)):
    actor = db.query(Actor).filter(Actor.id == actor_id).first()

    if not actor:
        raise HTTPException(404, "Actor not found")

    db.delete(actor)
    db.commit()

    return {"message": "Actor deleted"}