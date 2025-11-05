"""
Main module for the movie reservation system.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from movie_reservation.db.database import initdb


@asynccontextmanager
async def lifespan(
    _app: FastAPI,
):  # pylint: disable=unused-argument, redefined-outer-name
    """
    Lifespan context manager for the FastAPI application.
    """

    logging.info("database initialization")
    await initdb()
    yield
    logging.info("Shutting down")


app = FastAPI(lifespan=lifespan)
