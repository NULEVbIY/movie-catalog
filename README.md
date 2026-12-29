# Movie Catalog API

Учебный проект: FastAPI, SQLite, SQLAlchemy, Pydantic, Docker и Git.

## Запуск

Из корня проекта:

    docker build -t nule-movie-catalog .
    docker run --rm -d --name nule-movie-catalog -p 127.0.0.1:8100:8000 -v "$PWD/app:/app/app" -v nule-movie-data:/data nule-movie-catalog uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

Если make установлен, можно использовать make build и make run.
Bind Mount обновляет код, а Volume хранит базу movies.db между запусками.
Swagger: http://localhost:8100/docs (на удалённом сервере нужен SSH-туннель).

## Эндпоинты

| Метод | Путь | Назначение |
|---|---|---|
| GET | /movies | Все фильмы |
| POST | /movies | Создать фильм (201) |
| PUT | /movies/{id} | Обновить фильм |
| DELETE | /movies/{id} | Удалить фильм (204) |


Пример JSON для POST и PUT:

    {"title":"Inception","year":2010,"rating":8.8}

## Структура

- app/main.py — точка входа;
- app/core/config.py — настройки;
- app/database/db.py — подключение и сессии;
- app/models/movie.py — ORM-модель;
- app/schemas/movie.py — валидация;
- app/repositories/movie_repo.py — операции с БД;
- app/api/routes.py — маршруты;
- tests/test_api.py — тест CRUD на временной SQLite.

## Проверка и остановка

    docker exec -i nule-movie-catalog python - < tests/test_api.py
    docker logs --tail 50 nule-movie-catalog
    docker stop nule-movie-catalog

Тесты не используют рабочую базу. create_all создаёт отсутствующие таблицы, но не выполняет миграции.
