from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# ---------------- TASK SCHEMAS ----------------

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str
    priority: str

class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[str]
    priority: Optional[str]

class TaskResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: str
    priority: str
    owner_id: str
    created_at: datetime
    updated_at: datetime
