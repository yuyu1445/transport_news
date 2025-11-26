from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db import get_db
from backend.modello import IncidenteFerroviario
from backend.schemas import (
    IncidenteFerroviarioCreate,
    IncidenteFerroviarioUpdate,
    IncidenteFerroviarioOut
)

router = APIRouter(
    prefix="/incidenti-ferroviari",
    tags=["Incidenti Ferroviari"]
)


# ============================================================
# 🚀 CREATE — POST
# ============================================================
@router.post("/", response_model=IncidenteFerroviarioOut)
def crea_incidente_ferroviario(
    data: IncidenteFerroviarioCreate,
    db: Session = Depends(get_db)
):
    nuovo = IncidenteFerroviario(**data.dict())
    db.add(nuovo)
    db.commit()
    db.refresh(nuovo)
    return nuovo


# ============================================================
# 📥 READ ALL — GET
# ============================================================
@router.get("/", response_model=list[IncidenteFerroviarioOut])
def lista_incidenti_ferroviari(db: Session = Depends(get_db)):
    return db.query(IncidenteFerroviario).all()


# ============================================================
# 🔎 READ BY ID — GET
# ============================================================
@router.get("/{incidente_id}", response_model=IncidenteFerroviarioOut)
def get_incidente_ferroviario(
    incidente_id: int,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteFerroviario)
        .filter(IncidenteFerroviario.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")

    return incidente


# ============================================================
# ✏️ UPDATE — PUT
# ============================================================
@router.put("/{incidente_id}", response_model=IncidenteFerroviarioOut)
def aggiorna_incidente_ferroviario(
    incidente_id: int,
    update_data: IncidenteFerroviarioUpdate,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteFerroviario)
        .filter(IncidenteFerroviario.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")

    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(incidente, key, value)

    db.commit()
    db.refresh(incidente)
    return incidente


# ============================================================
# 🗑 DELETE — DELETE
# ============================================================
@router.delete("/{incidente_id}")
def elimina_incidente_ferroviario(
    incidente_id: int,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteFerroviario)
        .filter(IncidenteFerroviario.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")

    db.delete(incidente)
    db.commit()

    return {"message": "Incidente ferroviario eliminato con successo"}
