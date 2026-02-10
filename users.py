from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import User
from schemas import UserOut
from dependencies import get_db

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()
