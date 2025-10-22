from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.db import get_db
from backend.models import incidenti_aerei, incidenti_ferroviari, incidenti_marittimi
from sqlalchemy import func

router = APIRouter(prefix="/incidenti", tags=["incidenti"])

@router.get("/")
def get_all_incidenti(db: Session = Depends(get_db)):
    data = []

    # --- INCIDENTI FERROVIARI ---
    ferrovia = (
        db.query(
            incidenti_ferroviari.paese,
            incidenti_ferroviari.anno,
            func.count().label("count")
        )
        .group_by(incidenti_ferroviari.paese, incidenti_ferroviari.anno)
        .all()
    )
    for f in ferrovia:
        data.append({
            "paese": f.paese,
            "anno": f.anno,
            "tipo": "ferroviario",
            "numero": f.count
        })

    # --- INCIDENTI AEREI ---
    aerei = (
        db.query(
            incidenti_aerei.paese,
            incidenti_aerei.anno,
            func.count().label("count")
        )
        .group_by(incidenti_aerei.paese, incidenti_aerei.anno)
        .all()
    )
    for a in aerei:
        data.append({
            "paese": a.paese,
            "anno": a.anno,
            "tipo": "aereo",
            "numero": a.count
        })

    # --- INCIDENTI MARITTIMI ---
    marittimo = (
        db.query(
            incidenti_marittimi.paese,
            incidenti_marittimi.anno,
            func.count().label("count")
        )
        .group_by(incidenti_marittimi.paese, incidenti_marittimi.anno)
        .all()
    )
    for m in marittimo:
        data.append({
            "paese": m.paese,
            "anno": m.anno,
            "tipo": "marittimo",
            "numero": m.count
        })

    return data
