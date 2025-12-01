"""A module for hashing and verifying passwords"""

from datetime import datetime, timedelta

from jose import jwt
from passlib.context import CryptContext

from src.config import config

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    """A fuction to hash passwords"""
    password_hash = pwd_context.hash(password)
    return password_hash


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """A function to verify if the plain password is the same as the stored hashed password"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict):
    """
    Create a new access token.

    Args:
        data (dict): The data to encode in the token.

    Returns:
        str: The encoded JWT access token.
    """
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode, config.JWT_SECRET_KEY, algorithm=config.JWT_ALGORITHM
    )
    return encoded_jwt
