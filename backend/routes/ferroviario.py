from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from backend.db import get_db
from backend.schemas import incidenti_ferroviari, treniCreate
from backend.services import services_ferroviario

router = APIRouter(prefix="/treni", tags=["treni"])

@router.get("/", response_model=List[incidenti_ferroviari])
def get_all_treni(db: Session = Depends(get_db)):
    return services_ferroviario.get_all_treni(db)

@router.post("/", response_model=incidenti_ferroviari)
def treniCreate(treni: treniCreate, db: Session = Depends(get_db)):
    return services_ferroviario.treniCreate(treni, db)
