from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import httpx

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

OMDB_API_KEY = os.getenv("OMDB_API_KEY")

@app.get("/search")
async def search_omdb(q: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"https://www.omdbapi.com/?s={q}&apikey={OMDB_API_KEY}")
        data = r.json()
    if data.get("Response") == "False":
        return []
    return data.get("Search", [])


@app.get("/movies", response_model=List[schemas.MovieOut])
def get_movies(status: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Movie)
    if status:
        query = query.filter(models.Movie.status == status)
    return query.all()

@app.get("/search")
async def search_omdb(q: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"https://www.omdbapi.com/?s={q}&apikey={OMDB_API_KEY}")
        data = r.json()
    if data.get("Response") == "False":
        return []
    return data.get("Search", [])

@app.post("/movies", response_model=schemas.MovieOut)
async def add_movie(movie: schemas.MovieCreate, db: Session = Depends(get_db)):
    async with httpx.AsyncClient() as client:
       r = await client.get(f"https://www.omdbapi.com/?t={movie.title}&apikey={OMDB_API_KEY}")
       data = r.json()

    poster = data.get("Poster", "")
    description = data.get("Plot", "")

    db_movie = models.Movie(
        **movie.dict(),
        poster_url=poster if poster != "N/A" else "",
        description=description if description != "N/A" else ""
    )
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(movie)
    db.commit()
    return {"message": "Deleted"}

@app.patch("/movies/{movie_id}", response_model=schemas.MovieOut)
def update_status(movie_id: int, status: str, db: Session = Depends(get_db)):
    movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Not found")
    movie.status = status
    db.commit()
    db.refresh(movie)
    return movie

