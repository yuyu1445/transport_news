from sqlalchemy.orm import Session
from fastapi import HTTPException
from backend import models
from backend.schemas import naveCreate, aereiCreate, treniCreate

# -------------------------
# INCIDENTI AEREI
# -------------------------
def get_all_aerei(db: Session):
    return db.query(models.incidenti_aerei).all()


def get_aereo_by_id(aereo_id: int, db: Session):
    incidente = db.query(models.incidenti_aerei).filter(models.incidenti_aerei.id == aereo_id).first()
    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")
    return incidente


def create_aereo(incidente: aereiCreate, db: Session):
    db_incidente = models.incidenti_aerei(**incidente.dict())
    db.add(db_incidente)
    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def update_aereo(aereo_id: int, incidente: aereiCreate, db: Session):
    db_incidente = db.query(models.incidenti_aerei).filter(models.incidenti_aerei.id == aereo_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")

    for key, value in incidente.dict().items():
        setattr(db_incidente, key, value)

    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def delete_aereo(aereo_id: int, db: Session):
    db_incidente = db.query(models.incidenti_aerei).filter(models.incidenti_aerei.id == aereo_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente aereo non trovato")
    db.delete(db_incidente)
    db.commit()
    return {"message": "Incidente aereo eliminato con successo"}


# -------------------------
# INCIDENTI FERROVIARI
# -------------------------
def get_all_treni(db: Session):
    return db.query(models.incidenti_ferroviari).all()


def get_treno_by_id(treno_id: int, db: Session):
    incidente = db.query(models.incidenti_ferroviari).filter(models.incidenti_ferroviari.id == treno_id).first()
    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")
    return incidente


def create_treno(incidente: treniCreate, db: Session):
    db_incidente = models.incidenti_ferroviari(**incidente.dict())
    db.add(db_incidente)
    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def update_treno(treno_id: int, incidente: treniCreate, db: Session):
    db_incidente = db.query(models.incidenti_ferroviari).filter(models.incidenti_ferroviari.id == treno_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")

    for key, value in incidente.dict().items():
        setattr(db_incidente, key, value)

    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def delete_treno(treno_id: int, db: Session):
    db_incidente = db.query(models.incidenti_ferroviari.filter)(models.incidenti_ferroviari.id == treno_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente ferroviario non trovato")
    db.delete(db_incidente)
    db.commit()
    return {"message": "Incidente ferroviario eliminato con successo"}


# -------------------------
# INCIDENTI MARITTIMI
# -------------------------
def get_all_navi(db: Session):
    return db.query(models.incidenti_marittimi).all()


def get_nave_by_id(nave_id: int, db: Session):
    incidente = db.query(models.incidenti_marittimi).filter(models.incidenti_marittimi.id == nave_id).first()
    if not incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")
    return incidente


def create_nave(incidente: naveCreate, db: Session):
    db_incidente = models.incidenti_marittimi(**incidente.dict())
    db.add(db_incidente)
    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def update_nave(nave_id: int, incidente: naveCreate, db: Session):
    db_incidente = db.query(models.incidenti_marittimi).filter(models.incidenti_marittimi.id == nave_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")

    for key, value in incidente.dict().items():
        setattr(db_incidente, key, value)

    db.commit()
    db.refresh(db_incidente)
    return db_incidente


def delete_nave(nave_id: int, db: Session):
    db_incidente = db.query(models.incidenti_marittimi).filter(models.incidenti_marittimi.id == nave_id).first()
    if not db_incidente:
        raise HTTPException(status_code=404, detail="Incidente marittimo non trovato")
    db.delete(db_incidente)
    db.commit()
    return {"message": "Incidente marittimo eliminato con successo"}
