"""The Movie model table"""

from datetime import date
from typing import Optional

from sqlmodel import Field, SQLModel


class Movie(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(unique=True, index=True)
    description: str
    release_date: date
    duration_minutes: int
