"""Schema to read, create users and roles"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class RoleCreate(BaseModel):
    """A schema to create the role"""

    name: str
    description: str


class RoleRead(BaseModel):
    """A schema to read the role type"""

    id: int
    name: str
    description: str


class UserCreate(BaseModel):
    """A schema to create the user data"""

    username: str
    email: str
    password: str = Field(min_length=8)


class UserRead(BaseModel):
    """A schema to read the user data"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: str
    is_active: bool
    role: Optional[RoleRead] = None
    created_at: datetime
