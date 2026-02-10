from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate, TaskUpdate, TaskOut
from dependencies import get_db

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", response_model=TaskOut)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(**task.dict(), owner_id="demo-user")
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@router.get("/", response_model=list[TaskOut])
def list_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()
