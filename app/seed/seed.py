from .data import movies, actors, directors, movies_genre, movies_actor, genres
from app.models import Director, Actor, Genre, Movie, MoviesActor, MoviesGenre
from app.database import get_session, create_db_and_tables
from sqlmodel import text


def seed_data():
    session = get_session()

    session.exec(text("DELETE FROM moviesactor"))
    session.exec(text("DELETE FROM moviesgenre"))
    session.exec(text("DELETE FROM movie"))
    session.exec(text("DELETE FROM actor"))
    session.exec(text("DELETE FROM director"))
    session.exec(text("DELETE FROM genre"))

    session.add_all([Director(**d) for d in directors])
    session.add_all([Actor(**a) for a in actors])
    session.add_all([Genre(**g) for g in genres])
    session.add_all([Movie(**m) for m in movies])
    session.add_all([MoviesActor(**ma) for ma in movies_actor])
    session.add_all([MoviesGenre(**mg) for mg in movies_genre])

    session.commit()

def insert_new_data():
    session = get_session()
    # {
    #     "id": 4,
    #     "title": "Borderlands",
    #     "director_id": 4,
    #     "release_year": 2024,
    #     "image": "borderland.jpg"
    # }
    new_relation = [
       
        Movie(id=10, title= "Borderlands", director_id=1, release_year=2024, image="borderland.jpg"),
        Movie(id=11, title= "Borderlands", director_id=2, release_year=2024, image="borderland.jpg"),
        Movie(id=12, title= "Borderlands", director_id=3, release_year=2024, image="borderland.jpg"),


    ]

    session.add_all(new_relation)
    session.commit()

if __name__ == "__main__":
    # create_db_and_tables()
    seed_data()