from pydantic import BaseModel
from typing import Optional

class MovieCreate(BaseModel):
    title: str
    genre: Optional[str] = ""
    rating: Optional[float] = 0.0
    status: Optional[str] = "want_to_watch"

class MovieOut(MovieCreate):
    id: int
    poster_url: str
    description: str

    class Config:
        from_attributes = True