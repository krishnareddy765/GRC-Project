from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import APIRouter



router = APIRouter(prefix="/tasks", tags=["Tasks"])


import models
import schemas
from dependencies import get_db, get_current_user

# 1️⃣ Create router for tasks
router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# ---------------------------------------------------
# 2️⃣ CREATE TASK (STEP 2.6)
# POST /tasks
# ---------------------------------------------------
@router.post("/", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Validate status
    if task.status not in ["pending", "in_progress", "completed"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    # Validate priority
    if task.priority not in ["low", "medium", "high"]:
        raise HTTPException(status_code=400, detail="Invalid priority")

    new_task = models.Task(
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        owner_id=current_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get("/", response_model=list[schemas.TaskResponse])
def list_tasks(
    status: str | None = None,
    priority: str | None = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Start query
    query = db.query(models.Task)

    # 🔐 Ownership check
    if current_user.role.name != "admin":
        # Normal user → only own tasks
        query = query.filter(models.Task.owner_id == current_user.id)

    # 🔍 Filtering
    if status:
        query = query.filter(models.Task.status == status)

    if priority:
        query = query.filter(models.Task.priority == priority)

    # 📄 Pagination
    tasks = query.offset(offset).limit(limit).all()

    return tasks
