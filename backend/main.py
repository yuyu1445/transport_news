# backend/main.py
from fastapi import FastAPI

app = FastAPI(
    title="Confronto Sistemi di Trasporto",
    description="API per confrontare dati Eurostat su trasporto ferroviario, aereo e marittimo",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"status": "ok", "message": "API FastAPI attiva e funzionante"}
