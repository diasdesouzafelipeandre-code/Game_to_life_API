from pydantic import BaseModel, EmailStr, Field
from uuid import UUID, uuid4
from datetime import datetime

class CreateUser(BaseModel):
    email: str
    hashed_password: str
    nickname: str
class CreateCategory(BaseModel):
    category_name: str
    category_description: str
class CreateActivities(BaseModel):
    activity_name: str
    activity_description: str
    difficulty_id: UUID = Field(default_factory=uuid4)
    category_id: UUID = Field(default_factory=uuid4)
class CreateXPLog(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    activity_id: UUID = Field(default_factory=uuid4)
    amount: int
class CreateXPBalance(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    total_xp: int
class CreateUser_activity(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    activity_id: UUID = Field(default_factory=uuid4)
    status: str
    started_at: datetime
    finished_at: datetime
class CreateStreak(BaseModel):
    user_id: UUID = Field(default_factory=uuid4)
    current_streak: int
    longest_streak: int
    last_activity_date: datetime
class CreateDifficulty(BaseModel):
    name: str
    xp_multiplier: float
class UserLoginSchema(BaseModel):
    email: EmailStr = Field(...)
    password: str = Field(...)
    class Config:
        json_schema_extra = {
            "example": {
                "email": "abdulazeez@x.com",
                "password": "weakpassword"
            }
        }
