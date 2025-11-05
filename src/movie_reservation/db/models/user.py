"""The User and Role Model table"""

# from datetime import datetime
from datetime import datetime
from typing import List, Optional

from sqlalchemy import func as sa_func
from sqlmodel import Field, Relationship, SQLModel


class Role(SQLModel, table=True):
    """Role table to identify the user roles."""

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, index=True)
    description: str

    users: List["User"] = Relationship(back_populates="role")


class User(SQLModel, table=True):
    """User table"""

    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    is_active: bool = Field(default=True)

    # When the user was created
    created_at: datetime = Field(default=sa_func.now(), nullable=False)

    # The foreign key to the 'role' table
    role_id: Optional[int] = Field(default=None, foreign_key="role.id")

    # The relationship attribute to access the role object
    role: Optional["Role"] = Relationship(back_populates="users")
