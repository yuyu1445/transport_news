import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from backend.db import engine, Base
from backend.modello import IncidenteAereo


def crea_tabelle():
    """Crea tutte le tabelle nel database se non esistono."""
    print("🔧 Creazione tabelle nel database...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tabelle create!")


def importa_dati():
    csv_file = "tran_sf_aviaaw.csv"

    # ===========
    # 1) Legge CSV
    # ===========
    try:
        df = pd.read_csv(csv_file, encoding="latin1")
    except Exception as e:
        print(f"❌ Errore nel leggere il file CSV: {e}")
        return

    print("📌 Colonne trovate nel CSV:")
    print(df.columns.tolist())

    # ===========
    # 2) Mappa colonne
    # ===========
    column_map = {
        "Type of victim": "tipo_di_vittima",
        "geo": "paese",
        "TIME_PERIOD": "anno",
        "OBS_VALUE": "numero"
    }

    missing_cols = [col for col in column_map if col not in df.columns]
    if missing_cols:
        print(f"⚠️ Attenzione: colonne mancanti: {missing_cols}")

    df = df.rename(columns=column_map)

    # Prende solo le colonne che servono
    df = df[["tipo_di_vittima", "paese", "anno", "numero"]]

    print("📄 Anteprima dati:")
    print(df.head())

    # ===========
    # 3) Inserisce nel database
    # ===========
    db = Session(bind=engine)

    try:
        print("🚀 Inserimento dati nella tabella 'incidenti_aerei'...")

        for _, row in df.iterrows():
            record = IncidenteAereo(
                tipo_di_vittima=row["tipo_di_vittima"],
                paese=row["paese"],
                anno=int(row["anno"]),
                numero=float(row["numero"]) if pd.notna(row["numero"]) else 0
            )
            db.add(record)

        db.commit()
        print("✅ Inserimento completato!")

    except Exception as e:
        db.rollback()
        print(f"❌ Errore durante l'inserimento: {e}")
    finally:
        db.close()


def main():
    crea_tabelle()
    importa_dati()


if __name__ == "__main__":
    main()
