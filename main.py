from fastapi import FastAPI
import uvicorn

from mysite.api import (
    auth,
    movies,
    genres,
    actors,
    reviews,
    favorites,
    watchlist
)

from mysite.admin.setup import setup_admin

movie_app = FastAPI(
    title="Movie API"
)

movie_app.include_router(auth.auth_router)
movie_app.include_router(movies.router)
movie_app.include_router(genres.router)
movie_app.include_router(actors.router)
movie_app.include_router(reviews.router)
movie_app.include_router(favorites.router)
movie_app.include_router(watchlist.router)

setup_admin(movie_app)


@movie_app.get("/")
def home():
    return {
        "message": "Movie API"
    }


if __name__ == "__main__":
    uvicorn.run(movie_app, host="127.0.0.1", port=8000)