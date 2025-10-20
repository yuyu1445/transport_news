# main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from modello_database.db import SessionLocal, engine
from modello_database import Aereo


app = FastAPI(title="API Incidenti Aerei")

# Dependency per ottenere la sessione DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/incidenti")
def get_incidenti(db: Session = Depends(get_db)):
    # Seleziona solo i campi che vuoi
    incidenti = db.query(
        tipo_di_vittima,
        paese,
        anno,
        numero
    ).all()
    
    # Trasforma le tuple in dizionari
    return [
        {"tipo_di_vittima": i[0], "paese": i[1], "anno": i[2], "numero":i[3]}
        for i in incidenti
    ]
