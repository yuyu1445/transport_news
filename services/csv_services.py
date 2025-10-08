# backend/app/services/csv_service.py
import pandas as pd
from sqlalchemy.orm import Session
from db import SessionLocal, Base, engine
from modello_database.marittimo import marittimo  # puoi cambiare modello in base al CSV

# Crea le tabelle se non esistono
Base.metadata.create_all(bind=engine)

def import_csv_to_db(csv_path: str):
    """
    Legge un file CSV e inserisce i dati nella tabella selezionata
    """
    # Apri sessione
    db: Session = SessionLocal()
    
    try:
        # Leggi CSV
        df = pd.read_csv(csv_path)

        # Itera sulle righe e aggiungi al DB
        for _, row in df.iterrows():
            ship = marittimo(
                name=row.get("name"),      # nome colonna nel CSV
                emissions=row.get("emissions")  # nome colonna nel CSV
            )
            db.add(ship)

        db.commit()
        print(f"✅ Inseriti {len(df)} record nel database.")

    except Exception as e:
        db.rollback()
        print(f"❌ Errore durante l'import CSV: {e}")

    finally:
        db.close()
