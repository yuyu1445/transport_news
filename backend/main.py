from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend import models
from backend.db import engine
from backend.routes import aereo
from backend.routes import ferroviario
from backend.routes import marittimo
from backend.db import get_db  

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Transport News API",
    description="CRUD API per gestire i dati dei trasporti europei",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(aereo.router)
app.include_router(marittimo.router)
app.include_router(ferroviario.router)

@app.get("/")
def read_root():
    return {"message": "API is running. Visit /docs for Swagger"}