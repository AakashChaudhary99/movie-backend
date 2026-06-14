from fastapi import FastAPI
from app.routes.movie import router as movie_router
from app.routes.actor import router as actor_router
from app.routes.director import router as director_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
app = FastAPI(title="Movie Explorer")

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# mount route to serve static images
app.mount('/uploads', StaticFiles(directory=str(UPLOAD_DIR)))

app.include_router(movie_router)
app.include_router(actor_router)
app.include_router(director_router)
@app.get('/')
def health():
    return {"message": "OK"}