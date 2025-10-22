from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from backend.db import get_db
from backend.schemas import incidenti_aerei, aereiCreate
from backend.services import services_aereo

router = APIRouter(prefix="/aereo", tags=["aereo"])

@router.get("/", response_model=List[incidenti_aerei])
def get_all_aereo(db: Session = Depends(get_db)):
    return services_aereo.get_all_aereo(db)

@router.post("/", response_model=incidenti_aerei)
def aereiCreate(aereo: aereiCreate, db: Session = Depends(get_db)):
    return services_aereo.aereiCreate(aereo, db)
