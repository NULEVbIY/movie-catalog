from fastapi import FastAPI

app = FastAPI(title="Movie Catalog")


@app.get("/")
def root():
    return {"message": "Welcome to Movie Catalog"}


@app.get("/movies")
def get_movies():
    return ["Interstellar", "Inception"]


@app.get("/genres")
def get_genres():
    return ["Drama", "Comedy", "Action"]
