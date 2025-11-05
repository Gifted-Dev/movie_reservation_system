"""
Configuration module for the movie reservation system.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


# pylint: disable=too-few-public-methods
class Settings(BaseSettings):
    """To connect to the .environment file"""

    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


config = Settings()
