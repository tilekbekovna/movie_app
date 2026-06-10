from sqladmin import ModelView

from mysite.database.model import (
    UserProfile,
    Genre,
    Movie,
    Actor,
    Review,
    Favorite,
    WatchList
)


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = "__all__"
    name = "User"
    name_plural = "Users"


class GenreAdmin(ModelView, model=Genre):
    column_list = "__all__"
    name = "Genre"
    name_plural = "Genres"


class MovieAdmin(ModelView, model=Movie):
    column_list = "__all__"
    name = "Movie"
    name_plural = "Movies"


class ActorAdmin(ModelView, model=Actor):
    column_list = "__all__"
    name = "Actor"
    name_plural = "Actors"


class ReviewAdmin(ModelView, model=Review):
    column_list = "__all__"
    name = "Review"
    name_plural = "Reviews"


class FavoriteAdmin(ModelView, model=Favorite):
    column_list = "__all__"
    name = "Favorite"
    name_plural = "Favorites"


class WatchListAdmin(ModelView, model=WatchList):
    column_list = "__all__"
    name = "WatchList"
    name_plural = "WatchLists"