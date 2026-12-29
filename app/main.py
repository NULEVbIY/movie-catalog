# Точка входа: создаём таблицу и подключаем маршруты.
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import APP_NAME, APP_VERSION
from app.database.db import Base, engine
from app.models.movie import Movie
from app.api.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=APP_NAME, version=APP_VERSION, lifespan=lifespan)
app.include_router(router)
