"""The User Service Logic"""

from fastapi import HTTPException, status
from sqlmodel import func, select
from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.db.models.user import Role, User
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

    async def get_all_users(self, session: AsyncSession) -> list[User]:
        """Retrieve all users from the database."""
        statement = select(User)
        result = await session.exec(statement)
        users = result.all()
        return users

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

        # Helper to create roles if they don't exist
        async def get_or_create_role(name: str, description: str) -> Role:
            role_statement = select(Role).where(Role.name == name)
            result = await session.exec(role_statement)
            role = result.first()
            if not role:
                role = Role(name=name, description=description)
                session.add(role)
                await session.commit()
                await session.refresh(role)
            return role

        # Ensure "admin" and "user" roles exist
        admin_role = await get_or_create_role("admin", "Administrator role")
        user_role = await get_or_create_role("user", "Regular user role")

        # Check if this is the first user to register
        user_count_statement = select(func.count(User.id)).select_from(User)
        user_count = (await session.exec(user_count_statement)).first()

        role_to_assign = admin_role if user_count == 0 else user_role

        # Hash the plain-text password
        hashed_password = get_password_hash(user_data.password)

        # Create a new User instance, explicitly passing fields
        # This prevents accidentally passing the plain password to the model
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password,
            role_id=role_to_assign.id,
        )

        # Add the user to session
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)

        # We need to refresh the relationship to load the role object
        await session.refresh(new_user, ["role"])

        return new_user
