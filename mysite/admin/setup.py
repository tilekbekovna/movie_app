from .views import (
    UserProfileAdmin,
    GenreAdmin,
    MovieAdmin,
    ActorAdmin,
    ReviewAdmin,
    FavoriteAdmin,
    WatchListAdmin
)

from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)

    admin.add_view(UserProfileAdmin)
    admin.add_view(GenreAdmin)
    admin.add_view(MovieAdmin)
    admin.add_view(ActorAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(FavoriteAdmin)
    admin.add_view(WatchListAdmin)