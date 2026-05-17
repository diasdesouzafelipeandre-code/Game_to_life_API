from fastapi import FastAPI, HTTPException, Form, Depends, APIRouter
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status
from app.db import User, create_db_and_tables, get_async_session, Categories, Activities, XPLog, XPBalance, User_Activities, Streak, Difficulty
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from app.schemas import (CreateUser, CreateCategory, CreateActivities, CreateXPLog, CreateXPBalance,
                         CreateUser_activity, CreateStreak, CreateDifficulty, UserLoginSchema)
from app.auth.auth_handler import sign_jwt, decode_jwt
import uuid


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
security = HTTPBearer()
auth_router = APIRouter(prefix="/auth/jwt", tags=["auth"])
app.include_router(auth_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

async def authenticate_user(data: UserLoginSchema, session: AsyncSession = Depends(get_async_session)):
    result = await session.execute(select(User).where(User.email == data.email))
    user = result.scalar_one_or_none()
    if user is None or user.hashed_password != data.password:
        return None
    return user

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: AsyncSession = Depends(get_async_session),
):
    payload = decode_jwt(credentials.credentials)
    user_id = payload.get("user_id") if payload else None
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    try:
        user_uuid = uuid.UUID(user_id)
    except (ValueError, TypeError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")

    result = await session.execute(select(User).where(User.id == user_uuid))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

@app.post("/login")
async def login(data: UserLoginSchema, session: AsyncSession = Depends(get_async_session)):
    user = await authenticate_user(data, session)
    if user:
        token = sign_jwt(str(user.id))
        return token
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

@auth_router.post("/login")
async def auth_login(data: UserLoginSchema, session: AsyncSession = Depends(get_async_session)):
    user = await authenticate_user(data, session)
    if user:
        return sign_jwt(str(user.id))
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

@app.post("/user")
async def create_user(
    user: CreateUser,
    session: AsyncSession = Depends(get_async_session)
):
    db_user = User(
        email=user.email,
        hashed_password= user.hashed_password,
        nickname=user.nickname
    )
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user
@app.post("/categories")
async def create_categories(
        categories: CreateCategory,
        session: AsyncSession = Depends(get_async_session)
):
    db_categories = Categories(
        name=categories.category_name,
        description=categories.category_description
    )
    session.add(db_categories)
    await session.commit()
    await session.refresh(db_categories)
    return db_categories
@app.post("/activities")
async def create_activities(
        activities: CreateActivities,
        session: AsyncSession = Depends(get_async_session)
):
    db_activity = Activities(
        name=activities.activity_name,
        description=activities.activity_description,
        difficulty_id= activities.difficulty_id,
        category_id=activities.category_id
    )
    session.add(db_activity)
    await session.commit()
    await session.refresh(db_activity)
    return db_activity

@app.post("/xplog")
async def create_XP(
    xplog: CreateXPLog,
    session: AsyncSession = Depends(get_async_session)
):
    db_XPLog = XPLog(
        user_id=xplog.user_id,
        activity_id=xplog.activity_id,
        amount=xplog.amount
    )
    session.add(db_XPLog)
    await session.commit()
    await session.refresh(db_XPLog)
    return db_XPLog
@app.post("/xpbalance")
async def create_XPBalance(
        xpbalance: CreateXPBalance,
        session: AsyncSession = Depends(get_async_session)
):
    db_XPBalance = XPBalance(
        user_id=xpbalance.user_id,
        total_xp=xpbalance.total_xp
    )
    session.add(db_XPBalance)
    await session.commit()
    await session.refresh(db_XPBalance)
    return db_XPBalance
@app.post("/user_activity")
async def create_user_activity(
        user_activity: CreateUser_activity,
        session: AsyncSession = Depends(get_async_session)
):
    db_User_Activities = User_Activities(
        user_id=user_activity.user_id,
        activity_id=user_activity.activity_id,
        status=user_activity.status,
        started_at=user_activity.started_at,
        finished_at=user_activity.finished_at
    )
    session.add(db_User_Activities)
    await session.commit()
    await session.refresh(db_User_Activities)
    return db_User_Activities
@app.post("/difficulty")
async def create_difficulty(
        difficulty: CreateDifficulty,
        session: AsyncSession = Depends(get_async_session)
):
    db_difficulty = Difficulty(
        name=difficulty.name,
        xp_multiplier=difficulty.xp_multiplier
    )
    session.add(db_difficulty)
    await session.commit()
    await session.refresh(db_difficulty)
    return db_difficulty

@app.post("/streaks")
async def create_streak(
        streak: CreateStreak,
        session: AsyncSession = Depends(get_async_session)
):
    db_streak = Streak(
        user_id=streak.user_id,
        current_streak=streak.current_streak,
        longest_streak=streak.longest_streak,
        last_activity_date=streak.last_activity_date
    )
    session.add(db_streak)
    await session.commit()
    await session.refresh(db_streak)
    return db_streak

## GET Classes

@app.get("/users")
async def get_users(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):

    results = await session.execute(select(User))
    users = [row[0] for row in results]

    users_data = []

    for user in users:
        users_data.append(
            {
            "id": str(user.id),
            "email":str(user.email),
            "hashed_password":str(user.hashed_password),
            "nickname":str(user.nickname)
            }
        )
    return {"users":users_data}

@app.get("/categories")
async def get_categories(session: AsyncSession = Depends (get_async_session)):
    results = await session.execute(select(Categories))
    categories = [row[0] for row in results]

    categories_data = []

    for category in categories:
        categories_data.append(
            {
                "id": str(category.id),
                "name": str(category.name),
                "description":str(category.description)
            }
        )
    return {"categories":categories_data}
@app.get("/activities")
async def get_activities(session: AsyncSession = Depends (get_async_session)):
    results = await session.execute(select(Activities))
    activities = [row[0] for row in results]

    activities_data = []

    for activity in activities:
        activities_data.append(
            {
            "id":str(activity.id),
            "name":str(activity.name),
            "description":str(activity.description),
            "difficulty_id":str(activity.difficulty_id),
            "category_id":str(activity.category_id)
            }
        )
    return {"activities":activities_data}

@app.get("/xplog")
async def get_xplog(session: AsyncSession = Depends(get_async_session)):
    results = await session.execute(select(XPLog))
    xplogs = [row[0] for row in results]

    xplog_data = []
    for xplog in xplogs:
        xplog_data.append(
            {
                "id": str(xplog.id),
                "user_id": str(xplog.user_id),
                "activity_id": str(xplog.activity_id),
                "amount": str(xplog.amount),
                "creation_time": str(xplog.creation_time)
            }
        )
    return {"xplog": xplog_data}

@app.get("/xpbalance")
async def get_xpbalance(session: AsyncSession = Depends(get_async_session)):
    results = await session.execute(select(XPBalance))
    xpbalances = [row[0] for row in results]

    xpbalances_data = []
    for balance in xpbalances:
        xpbalances_data.append(
            {
                "user_id": str(balance.user_id),
                "total_xp": str(balance.total_xp)
            }
        )
    return {"xpbalance": xpbalances_data}

@app.get("/user_activity")
async def get_user_activity(session: AsyncSession = Depends(get_async_session)):
    results = await session.execute(select(User_Activities))
    user_activities = [row[0] for row in results]

    user_activities_data = []
    for ua in user_activities:
        user_activities_data.append(
            {
                "id": str(ua.id),
                "user_id": str(ua.user_id),
                "activity_id": str(ua.activity_id),
                "status": str(ua.status),
                "started_at": str(ua.started_at),
                "finished_at": str(ua.finished_at)
            }
        )
    return {"user_activity": user_activities_data}

@app.get("/difficulty")
async def get_difficulty(session: AsyncSession = Depends(get_async_session)):
    results = await session.execute(select(Difficulty))
    difficulties = [row[0] for row in results]

    difficulty_data = []
    for difficulty in difficulties:
        difficulty_data.append(
            {
                "id": str(difficulty.id),
                "name": str(difficulty.name),
                "xp_multiplier": str(difficulty.xp_multiplier)
            }
        )
    return {"difficulty": difficulty_data}

@app.get("/streaks")
async def get_streaks(session: AsyncSession = Depends (get_async_session)):
    results = await session.execute(select(Streak))
    streaks = [row[0] for row in results]

    streaks_data = []

    for streak in streaks:
        streaks_data.append(
            {
                "user_id": str(streak.user_id),
                "current_streak": str(streak.current_streak),
                "longest_streak": str(streak.longest_streak),
                "last_activity_date": str(streak.last_activity_date)
            }
        )
    return {"streaks": streaks_data}

