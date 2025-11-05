"""The User Service Logic"""

from fastapi import HTTPException, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.db.models.user import User
from movie_reservation.schemas.user import UserCreate
from movie_reservation.security import get_password_hash


class UserService:
    """Service class for user-related operations."""

    async def get_user_by_email(self, email: str, session: AsyncSession):
        """Retrieve the user by email address"""

        statement = select(User).where(User.email == email)
        result = await session.exec(statement)
        return result.first()

    async def get_user_by_username(self, username: str, session: AsyncSession):
        """Retrieve the user by username"""

        statement = select(User).where(User.username == username)
        result = await session.exec(statement)

        return result.first()

    async def create_user(self, user_data: UserCreate, session: AsyncSession):
        """A function to create the user"""

        # Check if user or username already exists
        user = await self.get_user_by_email(email=user_data.email, session=session)
        username = await self.get_user_by_username(
            username=user_data.username, session=session
        )

        if user or username:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email or Username already registered",
            )

        # Hash the plain-text password
        hashed_password = get_password_hash(user_data.password)

        # Create a new User instance, explicitly passing fields
        # This prevents accidentally passing the plain password to the model
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password,
        )

        # Add the user to session
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)

        return new_user
