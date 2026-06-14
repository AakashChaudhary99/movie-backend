
from sqlmodel import create_engine, Session, SQLModel

sqlite_file_name = "movies.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def get_session():
    return Session(engine)


# def create_db_and_tables():
#     with Session(engine) as session:
#         yield session