from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal

# =========================
# DATABASE DEPENDENCY
# =========================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================
# AUTH (TEMP DUMMY USER)
# =========================
def get_current_user():
    """
    TEMP user until JWT is added
    """
    return {
        "id": 1,
        "role": "admin"  # change to "user" to test user access
    }


# =========================
# ADMIN CHECK
# =========================
def require_admin(user: dict = Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access only"
        )
    return user
