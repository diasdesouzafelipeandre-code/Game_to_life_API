import asyncio
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.db import Base, Difficulty, Categories, Activities

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

async def populate_db():
    engine = create_async_engine(DATABASE_URL)
    async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

    # Create tables if not exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session_maker() as session:
        # Check if data already exists
        result = await session.execute(select(Difficulty))
        if result.first():
            print("Data already exists. Skipping insertion.")
            return

        # Insert Difficulties
        easy = Difficulty(id=uuid.uuid4(), name="easy", xp_multiplier=1.0)
        medium = Difficulty(id=uuid.uuid4(), name="medium", xp_multiplier=1.5)
        hard = Difficulty(id=uuid.uuid4(), name="hard", xp_multiplier=2.0)
        session.add_all([easy, medium, hard])
        await session.flush()

        # Insert Categories
        study = Categories(id=uuid.uuid4(), name="Study", description="Educational activities")
        exercise = Categories(id=uuid.uuid4(), name="Exercise", description="Physical activities")
        hobby = Categories(id=uuid.uuid4(), name="Hobby", description="Leisure activities")
        session.add_all([study, exercise, hobby])
        await session.flush()

        # Insert Activities
        read_book = Activities(
            id=uuid.uuid4(),
            name="Read a book",
            description="Read for 30 minutes",
            difficulty_id=easy.id,
            category_id=study.id
        )
        run = Activities(
            id=uuid.uuid4(),
            name="Run 5km",
            description="Go for a run",
            difficulty_id=medium.id,
            category_id=exercise.id
        )
        play_guitar = Activities(
            id=uuid.uuid4(),
            name="Play guitar",
            description="Practice guitar for 20 minutes",
            difficulty_id=easy.id,
            category_id=hobby.id
        )
        session.add_all([read_book, run, play_guitar])

        await session.commit()
        print("Base data inserted successfully.")

if __name__ == "__main__":
    asyncio.run(populate_db())