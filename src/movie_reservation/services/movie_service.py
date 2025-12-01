"The Movie Service Logic"

from fastapi import HTTPException, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from movie_reservation.db.models.movie import Movie
from movie_reservation.schemas.movie import MovieCreate


class MovieService:
    "This contains the methods for movies"

    async def get_movie_by_title(
        self, title: str, session: AsyncSession
    ) -> Movie | None:
        """Retrieve a movie by its title."""
        statement = select(Movie).where(Movie.title == title)
        result = await session.exec(statement)
        return result.first()

    async def get_all_movies(self, session: AsyncSession) -> list[Movie]:
        """Retrieve all movies from the database."""
        statement = select(Movie)
        result = await session.exec(statement)
        return result.all()

    async def create_movie(self, movie_data: MovieCreate, session: AsyncSession):
        """Creates a new movie in the database."""
        existing_movie = await self.get_movie_by_title(movie_data.title, session)
        if existing_movie:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Movie with title '{movie_data.title}' already exists.",
            )

        new_movie = Movie.model_validate(movie_data)
        session.add(new_movie)
        await session.commit()
        await session.refresh(new_movie)
        return new_movie
