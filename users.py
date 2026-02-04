from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
from database import SessionLocal
from dependencies import require_admin

router = APIRouter(prefix="/users", tags=["Users"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def list_users(
    db: Session = Depends(get_db),
    admin: models.User = Depends(require_admin)
):
    return db.query(models.User).all()
