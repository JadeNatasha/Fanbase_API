from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_db
from app.models.Actor import Actor

router = APIRouter(prefix="/actors", tags=["Actors"])

@router.get("/")
def get_actors(db: Session = Depends(get_db)):
    return db.exec(select(Actor)).all()