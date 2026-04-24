from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_db
from app.models.Info import Info

router = APIRouter(prefix="/info", tags=["Info"])

@router.get("/")
def get_info(db: Session = Depends(get_db)):
    return db.exec(select(Info)).all()