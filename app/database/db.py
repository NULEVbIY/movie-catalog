# Объекты для подключения к БД и работы через ORM.
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import DATABASE_URL

# Engine управляет соединениями; SessionLocal создаёт отдельные сессии.
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# Общий базовый класс всех моделей.
class Base(DeclarativeBase):
    pass

# FastAPI получает сессию на запрос и закрывает её после ответа.
def get_db():
    with SessionLocal() as session:
        yield session
