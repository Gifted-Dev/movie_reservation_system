"""A package for user api routes"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.api.dependencies import get_current_admin_user, get_current_user
from movie_reservation.db.database import get_session
from movie_reservation.db.models.user import User
from movie_reservation.schemas.user import UserCreate, UserRead
from movie_reservation.security import create_access_token, verify_password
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


@user_router.post(
    "/token",
)
async def user_login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session),
):
    """API Endpoint to allow a user to login and get a token."""
    user_service = UserService()
    user = await user_service.get_user_by_username(
        username=form_data.username, session=session
    )

    # 1. Check if user exists
    # 2. Check if password is correct
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 3. Create access token
    access_token = create_access_token(data={"sub": user.username})

    # 4. Return the token
    return {"access_token": access_token, "token_type": "bearer"}


@user_router.get("/me", response_model=UserRead)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    Fetch the currently logged-in user.
    """
    return current_user


@user_router.get("/", response_model=List[UserRead])
async def get_all_users(
    admin_user: User = Depends(get_current_admin_user),
    session: AsyncSession = Depends(get_session),
):
    """API Endpoint to fetch all users. Admin only."""
    user_service = UserService()
    users = await user_service.get_all_users(session=session)
    return users
