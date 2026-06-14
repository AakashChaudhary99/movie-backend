from fastapi import APIRouter, Depends, HTTPException, Query
from app.database import get_session
from app.models import Actor, MoviesActor
from sqlmodel import Session, select, text

router = APIRouter(prefix="/actor")

@router.get('/')
def get_actors(
    movie: str = Query(None),
    genre: str = Query(None),
    session: Session = Depends(get_session)
):
    statement = """
    select distinct a.id, a.name, a.dob
    from actor a
    left join moviesactor ma on a.id = ma.actor_id
    left join movie m on ma.movie_id = m.id
    left join moviesgenre mg on m.id = mg.movie_id
    left join genre g on mg.genre_id = g.id
    where 1=1
    """
    params = {}
    
    if movie:
        statement += " AND LOWER(m.title) LIKE LOWER(:movie)"
        params["movie"] = f"%{movie}%"
        
    if genre:
        statement += " AND LOWER(g.name) LIKE LOWER(:genre)"
        params["genre"] = f"%{genre}%"
        
    data = session.exec(text(statement), params=params).mappings().all()
    return data

@router.get('/{id}')
def get_actor_details(id: str, session: Session = Depends(get_session)):
    statement = text("""
        select
            a.id,
            a.name,
            a.dob,
            m.id as movie_id,
            m.title
        from actor a
        join moviesactor ma
            on a.id = ma.actor_id
        join movie m
            on ma.movie_id = m.id
        where a.id = :id
    """)

    data = session.exec(statement, params={"id": id}).mappings().all()
    if not data:
        raise HTTPException(status_code=404, detail="Actor not found")
    resp_obj = {
        "id": data[0].id,
        "name": data[0].name,
        "dob": data[0].dob,
        "movies": []
    }

    for d in data:
        resp_obj['movies'].append({"id": d['movie_id'], "title": d['title']})

    return resp_obj