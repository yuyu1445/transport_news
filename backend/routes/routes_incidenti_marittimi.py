from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db import get_db
from backend.modello import IncidenteMarittimo
from backend.schemas import (
    IncidenteMarittimoCreate,
    IncidenteMarittimoUpdate,
    IncidenteMarittimoOut
)

router = APIRouter(
    prefix="/incidenti-marittimi",
    tags=["Incidenti Marittimi"]
)


# ============================================================
# 🚀 CREATE — POST
# ============================================================
@router.post("/", response_model=IncidenteMarittimoOut)
def crea_incidente_marittimo(
    data: IncidenteMarittimoCreate,
    db: Session = Depends(get_db)
):
    nuovo = IncidenteMarittimo(**data.dict())
    db.add(nuovo)
    db.commit()
    db.refresh(nuovo)
    return nuovo


# ============================================================
# 📥 READ ALL — GET
# ============================================================
@router.get("/", response_model=list[IncidenteMarittimoOut])
def lista_incidenti_marittimi(db: Session = Depends(get_db)):
    return db.query(IncidenteMarittimo).all()


# ============================================================
# 🔎 READ BY ID — GET
# ============================================================
@router.get("/{incidente_id}", response_model=IncidenteMarittimoOut)
def get_incidente_marittimo(
    incidente_id: int,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteMarittimo)
        .filter(IncidenteMarittimo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")

    return incidente


# ============================================================
# ✏️ UPDATE — PUT
# ============================================================
@router.put("/{incidente_id}", response_model=IncidenteMarittimoOut)
def aggiorna_incidente_marittimo(
    incidente_id: int,
    update_data: IncidenteMarittimoUpdate,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteMarittimo)
        .filter(IncidenteMarittimo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")

    for field, value in update_data.dict(exclude_unset=True).items():
        setattr(incidente, field, value)

    db.commit()
    db.refresh(incidente)
    return incidente


# ============================================================
# 🗑 DELETE — DELETE
# ============================================================
@router.delete("/{incidente_id}")
def elimina_incidente_marittimo(
    incidente_id: int,
    db: Session = Depends(get_db)
):
    incidente = (
        db.query(IncidenteMarittimo)
        .filter(IncidenteMarittimo.id == incidente_id)
        .first()
    )

    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")

    db.delete(incidente)
    db.commit()

    return {"message": "Incidente marittimo eliminato con successo"}
