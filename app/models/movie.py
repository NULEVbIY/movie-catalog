# Импортируем инструменты объявления столбцов ORM-модели
from sqlalchemy.orm import Mapped, mapped_column

# Импортируем наш базовый класс из модуля базы данных
from app.database.db import Base


# Создаём ORM-модель фильма, наследуясь от Base
class Movie(Base):

    # Указываем название таблицы в SQLite
    __tablename__ = "movies"

    # Уникальный идентификатор фильма и первичный ключ
    id: Mapped[int] = mapped_column(primary_key=True)

    # Название фильма — строковый тип
    title: Mapped[str]

    # Год выпуска — целочисленный тип
    year: Mapped[int]

    # Жанр фильма — строковый тип
    genre: Mapped[str]

    # Рейтинг фильма — вещественное число
    rating: Mapped[float]
