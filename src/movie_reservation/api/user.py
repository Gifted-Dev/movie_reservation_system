"""A package for user api routes"""

from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.db.database import get_session
from movie_reservation.schemas.user import UserCreate, UserRead
from movie_reservation.services.user_service import UserService

user_router = APIRouter()


@user_router.post("/register", response_model=UserRead)
async def create_user(
    user_data: UserCreate, session: AsyncSession = Depends(get_session)
):
    """API Endpoint to register a new user."""
    user_service = UserService()
    new_user = await user_service.create_user(user_data=user_data, session=session)
    return new_user
