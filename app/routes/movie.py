from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select, text
from app.database import get_session
from app.models import Movie, Director

router = APIRouter(prefix="/movies")

@router.get('/')
def get_movies(
    genre: str = Query(None),
    director: str = Query(None),
    release_year: int = Query(None),
    actor: str = Query(None),
    search: str = Query(None),
    session: Session = Depends(get_session)
):
    statement = """
    select distinct m.id, m.title, m.image, d.name as director_name, m.release_year 
    from movie m 
    join director d on m.director_id = d.id
    left join moviesgenre mg on m.id = mg.movie_id
    left join genre g on mg.genre_id = g.id
    left join moviesactor ma on m.id = ma.movie_id
    left join actor a on ma.actor_id = a.id
    where 1=1
    """
    params = {}
    
    if genre:
        statement += " AND LOWER(g.name) = LOWER(:genre)"
        params["genre"] = genre
        
    if director:
        statement += " AND LOWER(d.name) LIKE LOWER(:director)"
        params["director"] = f"%{director}%"
        
    if release_year is not None:
        statement += " AND m.release_year = :release_year"
        params["release_year"] = release_year
        
    if actor:
        statement += " AND LOWER(a.name) LIKE LOWER(:actor)"
        params["actor"] = f"%{actor}%"

    if search:
        statement += """ AND (
            LOWER(m.title) LIKE LOWER(:search) OR 
            LOWER(d.name) LIKE LOWER(:search) OR 
            LOWER(g.name) LIKE LOWER(:search) OR 
            LOWER(a.name) LIKE LOWER(:search)
        )"""
        params["search"] = f"%{search}%"

    data = session.exec(text(statement), params=params).mappings().all()
    return data

@router.get('/genres')
def get_genres(session: Session = Depends(get_session)):
    statement = text("select distinct name from genre")
    data = session.exec(statement).all()
    return [row[0] for row in data]

@router.get('/{id}')
def get_movie_by_id(id: int, session: Session = Depends(get_session)):
    movie_directorStatement = text("""
        select m.*, d.name as director_name
        from movie m
        join director d
        on m.director_id = d.id
        where m.id=:id
    """)

    movieActorStatement = text("""
        select a.name, a.id
        from actor a
        join moviesactor ma
        on a.id = ma.actor_id
        where ma.movie_id=:id 
    """)

    movieGenreStatement = text("""
        select g.name
        from moviesgenre mg
        join genre g
        on g.id = mg.genre_id
        where mg.movie_id = :id
                               
    """)

    movie_director = session.exec(movie_directorStatement, params={"id": id}).mappings().all()
    movie_actor = session.exec(movieActorStatement, params={"id": id}).mappings().all()
    movie_genre = session.exec(movieGenreStatement, params={"id": id}).mappings().all()
    resp = {
        "id": movie_director[0].id,
        "title": movie_director[0].title,
        "release_year": movie_director[0].release_year,
        "director_name": movie_director[0].director_name,
        "director_id": movie_director[0].director_id,
        "image": movie_director[0].image,
        "actors": movie_actor,
        "genre": movie_genre

    }

    return resp
