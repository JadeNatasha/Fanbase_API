from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from sqlalchemy import func

from app.database import get_db
from app.models.Users import User

router = APIRouter(
    prefix="/characters",
    tags=["NeverBeast Characters"]
)

@router.get("/")
def read_characters(db: Session = Depends(get_db)):
    statement = select(User)
    return db.exec(statement).all()

@router.get("/{name}")
def read_character(name: str, db: Session = Depends(get_db)):
    statement = select(User).where(func.lower(User.name) == name.lower())
    character = db.exec(statement).first()

    if not character:
        raise HTTPException(
            status_code=404,
            detail="Fairy not found in Pixie Hollow"
        )

    return character