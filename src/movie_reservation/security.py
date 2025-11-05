"""A module for hashing and verifying passwords"""

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    hash = pwd_context.hash(password)
    return hash


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """A function to verify if the plain password is the same as the stored hashed password"""
    return pwd_context.verify(plain_password, hashed_password)
