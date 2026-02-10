from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, ConfigDict
from models import TaskStatus, TaskPriority


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role_id: UUID


class UserOut(BaseModel):
    id: str
    email: EmailStr
    role_id: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: TaskPriority


class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[TaskStatus]
    priority: Optional[TaskPriority]


class TaskOut(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: TaskStatus
    priority: TaskPriority
    owner_id: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
