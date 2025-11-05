"""
Database module for the movie reservation system.
"""

import logging

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from src.config import config

# |---- Create Async Engine ----|
engine = create_async_engine(config.DATABASE_URL, echo=True)

# Create a configured "Session" class.
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


# | --- Create Database Connection ----|
async def initdb():
    """Initialize database by creating all the tables."""

    try:
        logging.info("Initializing database...")
        async with engine.begin() as conn:
            # create all tables defined in sqlmodel metadata
            await conn.run_sync(SQLModel.metadata.create_all)
            logging.info("Database tables created successfully.")
    except Exception as e:
        logging.error("Error initializing database: %s", e)
        raise e


# | --- Create get_session() to get a new session ----|
async def get_session() -> AsyncSession:
    """Get a new session from the async session maker.

    Returns:
        AsyncSession: An async database session.
    """

    async with AsyncSessionLocal() as session:
        yield session
