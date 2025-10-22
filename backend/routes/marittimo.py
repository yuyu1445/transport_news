from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from backend.db import get_db
from backend.schemas import incidenti_marittimi, naveCreate
from backend.services import services_marittimo

router = APIRouter(prefix="/marittimo", tags=["marittimo"])

@router.get("/", response_model=List[incidenti_marittimi])
def get_all_marittimo(db: Session = Depends(get_db)):
    return services_marittimo.get_all_marittimo(db)

@router.post("/", response_model=incidenti_marittimi)
def naveCreate(marittimo: naveCreate, db: Session = Depends(get_db)):
    return services_marittimo.naveCreate(marittimo, db)
