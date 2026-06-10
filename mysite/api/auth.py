from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from mysite.database.db import SessionLocal
from mysite.database.model import UserProfile
from mysite.database.schema import (
    UserProfileInputSchema,
    UserLoginSchema
)

from passlib.context import CryptContext

auth_router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@auth_router.post("/register")
def register(
        user: UserProfileInputSchema,
        db: Session = Depends(get_db)
):
    existing_user = db.query(UserProfile).filter(
        UserProfile.username == user.username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_password = pwd_context.hash(
        user.password
    )

    new_user = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }


@auth_router.post("/login")
def login(
        user: UserLoginSchema,
        db: Session = Depends(get_db)
):
    db_user = db.query(UserProfile).filter(
        UserProfile.username == user.username
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    verify_password = pwd_context.verify(
        user.password,
        db_user.password
    )

    if not verify_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {
        "message": "Login successful",
        "user_id": db_user.id,
        "username": db_user.username
    }