from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.db.models.user import User
from movie_reservation.schemas.user import UserCreate
from movie_reservation.security import get_password_hash


class UserService:
    """Service class for user-related operations."""

    async def create_user(self, user_data: UserCreate, session: AsyncSession):
        """A function to create the user"""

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
