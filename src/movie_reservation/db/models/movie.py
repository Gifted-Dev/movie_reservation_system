"""The Movie model table"""

# from datetime import datetime
from datetime import datetime
from typing import Optional

from sqlalchemy import func as sa_func
from sqlmodel import Field, SQLModel


class Movie(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(unique=True, index=True)
    description: str
    release_date: datetime = Field(default=sa_func.now(), nullable=False)
    duration: int
