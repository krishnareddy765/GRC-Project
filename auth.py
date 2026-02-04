from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session


from database import SessionLocal
import models

from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/test")
def test_auth():
    return {"msg": "Auth router working"}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(db: Session = Depends(get_db)):
    """
    TEMP AUTH:
    Always returns first user.
    (Later replace with JWT)
    """
    user = db.query(models.User).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    return user
