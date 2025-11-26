from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import DB
from backend.db import Base, engine
# Import models so metadata is populated before create_all
import backend.modello  # noqa: F401

# CREA LE TABELLE SE NON ESISTONO
# ============================
Base.metadata.create_all(bind=engine)

# Import delle route
from backend.routes.routes_incidenti_ferroviari import router as router_ferroviari
from backend.routes.routes_incidenti_marittimi import router as router_marittimi
from backend.routes.routes_incidenti_aerei import router as router_aerei

app = FastAPI(
    title="Transport News API",
    description="API per la gestione degli incidenti: ferroviari, marittimi e aerei",
    version="1.0.0"
)

# ============================
# CORS (opzionale)
# ============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # oppure lista di domini consentiti
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================
# INCLUDE ROUTERS
# ============================
app.include_router(router_ferroviari)
app.include_router(router_marittimi)
app.include_router(router_aerei)


# ============================
# ROUTE DI TEST / HEALTH
# ============================
@app.get("/")
def root():
    return {"message": "Benvenuto nella Transport News API!"}

