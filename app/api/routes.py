# Четыре HTTP-операции каталога.
from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.repositories import movie_repo
from app.schemas.movie import MovieCreate, MovieRead, MovieUpdate

router = APIRouter()

@router.get("/movies", response_model=list[MovieRead])
def get_movies(db: Session = Depends(get_db)):
    return movie_repo.list_movies(db)

@router.post("/movies", response_model=MovieRead, status_code=201)
def create_movie(data: MovieCreate, db: Session = Depends(get_db)):
    return movie_repo.create_movie(db, data)

# Проверяем, существует ли фильм, перед изменением или удалением.
def require_movie(db: Session, movie_id: int):
    movie = movie_repo.get_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@router.put("/movies/{movie_id}", response_model=MovieRead)
def update_movie(movie_id: int, data: MovieUpdate, db: Session = Depends(get_db)):
    return movie_repo.update_movie(db, require_movie(db, movie_id), data)

@router.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie_repo.delete_movie(db, require_movie(db, movie_id))
    return Response(status_code=204)
