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
):
    """
    Lifespan context manager for the FastAPI application.
    """

    logging.info("database initialization")
    await initdb()
    yield
    logging.info("Shutting down")


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def health_check():
    """API Endpoint for health checks"""
    return {"status": "healthy"}
