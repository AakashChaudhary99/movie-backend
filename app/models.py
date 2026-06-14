from sqlmodel import SQLModel, Field
from datetime import date

class Movie(SQLModel, table=True):
    id: int = Field(primary_key=True)
    title: str
    director_id: int
    release_year: int
    image: str

class Actor(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str
    dob: date

class Director(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str
    dob: date

class Genre(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str

class MoviesActor(SQLModel, table=True):
    id: int
    movie_id: int = Field(foreign_key="movie.id", primary_key=True)
    actor_id: int = Field(foreign_key="actor.id", primary_key=True)

class MoviesGenre(SQLModel, table=True):
    id: int
    movie_id: int = Field(foreign_key="movie.id", primary_key=True)
    genre_id: int = Field(foreign_key="genre.id", primary_key=True)