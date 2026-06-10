from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional



class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    username: str
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    username: str

    class Config:
        from_attributes = True


class UserLoginSchema(BaseModel):
    username: str
    password: str


class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    username: Optional[str] = None


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"




class GenreCreate(BaseModel):
    name: str


class GenreRead(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class GenreUpdate(BaseModel):
    name: Optional[str] = None




class MovieCreate(BaseModel):
    title: str
    description: str
    release_year: int
    duration: int
    rating: float
    poster: str
    banner: str
    trailer_url: Optional[str] = None
    genre_id: int


class MovieRead(BaseModel):
    id: int
    title: str
    description: str
    release_year: int
    duration: int
    rating: float
    poster: str
    banner: str
    trailer_url: Optional[str]
    genre_id: int

    class Config:
        from_attributes = True


class MovieUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    release_year: Optional[int] = None
    duration: Optional[int] = None
    rating: Optional[float] = None
    poster: Optional[str] = None
    banner: Optional[str] = None
    trailer_url: Optional[str] = None
    genre_id: Optional[int] = None




class ActorCreate(BaseModel):
    full_name: str
    photo: str
    movie_id: int


class ActorRead(BaseModel):
    id: int
    full_name: str
    photo: str
    movie_id: int

    class Config:
        from_attributes = True


class ActorUpdate(BaseModel):
    full_name: Optional[str] = None
    photo: Optional[str] = None
    movie_id: Optional[int] = None



class FavoriteCreate(BaseModel):
    user_id: int
    movie_id: int


class FavoriteRead(BaseModel):
    id: int
    user_id: int
    movie_id: int

    class Config:
        from_attributes = True




class WatchListCreate(BaseModel):
    user_id: int
    movie_id: int


class WatchListRead(BaseModel):
    id: int
    user_id: int
    movie_id: int

    class Config:
        from_attributes = True




class ReviewCreate(BaseModel):
    user_id: int
    movie_id: int
    text: str
    stars: int


class ReviewRead(BaseModel):
    id: int
    user_id: int
    movie_id: int
    text: str
    stars: int
    created_at: datetime

    class Config:
        from_attributes = True


class ReviewUpdate(BaseModel):
    text: Optional[str] = None
    stars: Optional[int] = None