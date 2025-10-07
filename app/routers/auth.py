from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app import models, database

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    """
    Login user without password hashing (for testing).
    username = user email
    password = plain password
    """
    user = db.query(models.User).filter(models.User.email == form_data.username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Compare plain password directly
    if user.password != form_data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Fake token (no JWT yet)
    return {"access_token": f"token-for-{user.email}", "token_type": "bearer"}
