# Операции с базой данных.
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieUpdate

def list_movies(db: Session):
    # Получаем все фильмы.
    return db.scalars(select(Movie).order_by(Movie.id)).all()

def get_movie(db: Session, movie_id: int):
    # Находим запись по ID для изменения или удаления.
    return db.get(Movie, movie_id)

def create_movie(db: Session, data: MovieCreate):
    # Жанр оставлен в старой таблице для совместимости, но не нужен в API.
    movie = Movie(**data.model_dump(), genre="Unknown")
    db.add(movie)
    db.commit()
    db.refresh(movie)
    return movie

def update_movie(db: Session, movie: Movie, data: MovieUpdate):
    # Меняем три поля, сохраняя ID и старый жанр.
    movie.title = data.title
    movie.year = data.year
    movie.rating = data.rating
    db.commit()
    db.refresh(movie)
    return movie

def delete_movie(db: Session, movie: Movie):
    # Удаляем найденную запись.
    db.delete(movie)
    db.commit()
