# Pydantic проверяет три поля фильма.
from pydantic import BaseModel, ConfigDict, Field

class MovieCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    year: int = Field(ge=1888, le=2100)
    rating: float = Field(ge=0, le=10)

# PUT принимает те же три поля.
class MovieUpdate(MovieCreate):
    pass

# В ответе дополнительно возвращаем ID из базы.
class MovieRead(MovieCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
