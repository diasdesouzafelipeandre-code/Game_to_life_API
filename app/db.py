from collections.abc import AsyncGenerator
import uuid, datetime

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker
from sqlalchemy.orm import declarative_base, DeclarativeBase



DATABASE_URL = "sqlite+aiosqlite:///./test.db"


class Base(DeclarativeBase):
    pass



class User(Base):
    __tablename__ = "user"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    nickname = Column(String)
    creation_time = Column(DateTime, default=datetime.datetime.utcnow)

class Difficulty(Base):
    __tablename__ = "difficulty"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)  # easy,easy-medium, medium,medium-hard, hard
    xp_multiplier = Column(Float)

class Activities(Base):
    __tablename__ = "Activities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    description = Column(Text)
    difficulty_id = Column(UUID(as_uuid=True), ForeignKey("difficulty.id"))
    category_id = Column(UUID(as_uuid=True), ForeignKey("Categories.id"))

class XPLog(Base):
    __tablename__ = "XP"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"))
    activity_id = Column(UUID(as_uuid=True), ForeignKey("Activities.id"))
    amount = Column(Integer)
    creation_time = Column(DateTime, default=datetime.datetime.utcnow)

class XPBalance(Base):
    __tablename__ = "XPBalance"

    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"), primary_key=True)
    total_xp = Column(Integer,default=0)

class Categories(Base):
    __tablename__ = "Categories"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    description = Column(Text)



class User_Activities(Base):
    __tablename__ = "User_Activities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"))
    activity_id = Column(UUID(as_uuid=True), ForeignKey("Activities.id"))
    status = Column(String) #completed, in-progress, canceled
    started_at = Column(DateTime, default=datetime.datetime.utcnow)
    finished_at = Column(DateTime)

class Streak(Base):
    __tablename__ = "streaks"

    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"), primary_key=True)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    last_activity_date = Column(DateTime)




engine = create_async_engine(DATABASE_URL)
async_session_maker =async_sessionmaker(engine, expire_on_commit=False)


async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
async def get_async_session() -> AsyncSession:
    async with async_session_maker() as session:
        yield session
