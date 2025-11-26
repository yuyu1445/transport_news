from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from backend.db import get_db
from backend.modello import IncidenteAereo
from backend.schemas import (
    IncidenteAereoCreate,
    IncidenteAereoUpdate,
    IncidenteAereoOut,
    PaginatedIncidenteAereo
)

router = APIRouter(
    prefix="/incidenti-aerei",
    tags=["Incidenti Aerei"]
)


# ==================================
# 🚀 CREATE — POST
# ==================================
@router.post("/", response_model=IncidenteAereoOut)
def crea_incidente_aereo(data: IncidenteAereoCreate, db: Session = Depends(get_db)):
    nuovo = IncidenteAereo(**data.dict())
    db.add(nuovo)
    db.commit()
    db.refresh(nuovo)
    return nuovo


# ==================================
# 📥 READ ALL — GET
# ==================================
@router.get("/", response_model=PaginatedIncidenteAereo)
def lista_incidenti_aerei(
    page: int = Query(1, ge=1),
    per_page: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    total = db.query(IncidenteAereo).count()
    skip = (page - 1) * per_page
    incidenti = db.query(IncidenteAereo).offset(skip).limit(per_page).all()

    return PaginatedIncidenteAereo(
        total=total,
        page=page,
        per_page=per_page,
        items=incidenti
    )



# ==================================
# 🔎 READ BY ID — GET
# ==================================
@router.get("/{incidente_id}", response_model=IncidenteAereoOut)
def get_incidente_aereo(incidente_id: int, db: Session = Depends(get_db)):
    incidente = (
        db.query(IncidenteAereo)
        .filter(IncidenteAereo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")

    return incidente


# ==================================
# ✏️ UPDATE — PUT
# ==================================
@router.put("/{incidente_id}", response_model=IncidenteAereoOut)
def aggiorna_incidente_aereo(
    incidente_id: int,
    update_data: IncidenteAereoUpdate,
    db: Session = Depends(get_db)
):

    incidente = (
        db.query(IncidenteAereo)
        .filter(IncidenteAereo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")

    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(incidente, key, value)

    db.commit()
    db.refresh(incidente)
    return incidente


# ==================================
# 🗑 DELETE — DELETE
# ==================================
@router.delete("/{incidente_id}")
def elimina_incidente_aereo(incidente_id: int, db: Session = Depends(get_db)):

    incidente = (
        db.query(IncidenteAereo)
        .filter(IncidenteAereo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")

    db.delete(incidente)
    db.commit()

    return {"message": "Incidente aereo eliminato con successo"}
