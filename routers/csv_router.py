# backend/app/routers/csv_router.py
from fastapi import APIRouter
from services.csv_services import import_csv_to_db

router = APIRouter(prefix="/csv", tags=["CSV"])

@router.post("/import")
def import_csv():
    # Percorso del CSV (modifica con il tuo path)
    csv_path = "./backend/app/data/ships.csv"
    import_csv_to_db(csv_path)
    return {"message": "✅ CSV importato nel database"}
