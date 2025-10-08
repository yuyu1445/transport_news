# routers/eurostat.py
from fastapi import APIRouter
from services.eurostat_client import import_transport_data

router = APIRouter(prefix="/eurostat", tags=["Eurostat"])

@router.get("/import")
def import_data():
    import_transport_data()
    return {"message": "Dati Eurostat importati nel database"}
