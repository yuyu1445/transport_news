# backend/app/main.py
from fastapi import FastAPI
from .db import engine, Base  # import relativo

# crea tabelle
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Transport API")

@app.get("/")
def root():
    return {"message": "Backend attivo 🚀"}
