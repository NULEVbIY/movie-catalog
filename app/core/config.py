# Общие настройки приложения.
import os

APP_NAME = "Movie Catalog API"
APP_VERSION = "1.0.0"
# Переменная окружения позволяет использовать отдельную БД при тестах.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:////data/movies.db")
