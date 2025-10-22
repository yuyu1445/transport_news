from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# importa i router
from backend.routes.aereo import router as incidenti_aerei_router
from backend.routes.marittimo import router as incidenti_marittimi_router
from backend.routes.ferroviario import router as incidenti_ferroviari_router

app = FastAPI()

# Abilita CORS per permettere al frontend di accedere ai dati
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # oppure ["http://localhost:3000"] se usi React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Includi i router
app.include_router(incidenti_aerei_router)
app.include_router(incidenti_marittimi_router)
app.include_router(incidenti_ferroviari_router)

@app.get("/")
def root():
    return {"messaggio": "Server FastAPI attivo!"}