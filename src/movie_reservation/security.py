from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    """A function to get the password hash"""
    hash = pwd_context.hash(password)
    return hash


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """A function to verify if the plain password is the same as the stored hashed password"""
    return pwd_context.verify(plain_password, hashed_password)
