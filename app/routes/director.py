from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select, text, Session
from app.database import get_session

router = APIRouter(prefix="/director")

@router.get('/{id}')
def get_director_detail(id: str, session: Session = Depends(get_session)):
    statement = text("""
        select d.id, d.name, m.title, m.id as movie_id, m.image
        from director d
        join movie m on d.id = m.director_id
        where d.id = :id
    """)

    data = session.exec(statement, params={"id": id}).mappings().all()

    if not data:
        raise HTTPException(status_code=404, detail="Director not found")

    resp_obj = {
        "id": data[0].id,
        "name": data[0].name,
        "movies": []
    }

    for d in data:
        resp_obj['movies'].append({"id": d['movie_id'], "name": d["title"], "image": d['image']})
    
    return resp_obj