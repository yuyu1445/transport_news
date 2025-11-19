from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import delle route
from routes_incidenti_ferroviari import router as router_ferroviari
from routes_incidenti_marittimi import router as router_marittimi
from routes_incidenti_aerei import router as router_aerei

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

