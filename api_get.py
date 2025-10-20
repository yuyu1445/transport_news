# main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from modello_database.db import SessionLocal, engine
from modello_database import aereo

url = "http://127.0.0.1:8000/incidenti_aerei"


app = FastAPI(title="API Incidenti Aerei")

# Dependency per ottenere la sessione DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/incidenti_aerei")
def get_incidenti(db: Session = Depends(get_db)):
    incidenti_aerei = db.query(aereo).all()
    return [
        {
            "tipo_di_vittima": i.tipo_di_vittima,
            "paese": i.paese,
            "anno": i.anno,
            "numero": i.numero
        }
        for i in incidenti_aerei
    ]


