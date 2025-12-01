"""The Movie Schema"""

from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


class MovieCreate(BaseModel):
    title: str
    description: str
    release_date: date
    duration_minutes: int


class MovieRead(BaseModel):
    id: int
    title: str
    description: str
    release_date: date
    duration_minutes: int

    model_config = ConfigDict(from_attributes=True)


class MovieUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    release_date: Optional[date] = None
    duration_minutes: Optional[int] = None
