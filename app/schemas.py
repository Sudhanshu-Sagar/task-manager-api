from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from .models import TaskStatus  # ✅ import Enum from models


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None


class TaskStatusUpdate(BaseModel):
    status: TaskStatus