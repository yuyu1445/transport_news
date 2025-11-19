import pandas as pd
from sqlalchemy.orm import Session
from db import engine, Base
from models import IncidenteFerroviario


def crea_tabella():
    """Crea la tabella incidenti_ferroviari nel database."""
    print("🔧 Creazione tabella incidenti_ferroviari...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tabella creata!")


def importa_csv():
    csv_file = "rail_ac_catnmbr.csv"

    # ===============================
    # 1) LETTURA CSV
    # ===============================
    try:
        df = pd.read_csv(csv_file, encoding="latin1", errors="ignore")
    except Exception as e:
        print(f"❌ Errore nel leggere il file CSV: {e}")
        return

    print("📌 Colonne trovate nel CSV:")
    print(df.columns.tolist())

    # ===============================
    # 2) MAPPATURA COLONNE
    # ===============================
    column_map = {
        "Accident": "tipo_di_incidente",
        "geo": "paese",
        "TIME_PERIOD": "anno",
        "OBS_VALUE": "numero"
    }

    missing = [c for c in column_map if c not in df.columns]
    if missing:
        print(f"⚠️ Colonne mancanti nel CSV: {missing}")
        return

    df = df.rename(columns=column_map)
    df = df[["tipo_di_incidente", "paese", "anno", "numero"]]

    print("📄 Anteprima dati convertiti:")
    print(df.head())

    # ===============================
    # 3) INSERIMENTO NEL DATABASE
    # ===============================
    session = Session(bind=engine)

    try:
        print("🚀 Inserimento dati nella tabella incidenti_ferroviari...")

        for _, row in df.iterrows():
            inc = IncidenteFerroviario(
                tipo_di_incidente=row["tipo_di_incidente"],
                paese=row["paese"],
                anno=int(row["anno"]),
                numero=int(row["numero"]) if pd.notna(row["numero"]) else 0
            )
            session.add(inc)

        session.commit()
        print("✅ Inserimento completato!")

    except Exception as e:
        session.rollback()
        print(f"❌ Errore nell'inserimento dei dati: {e}")

    finally:
        session.close()


def main():
    crea_tabella()
    importa_csv()


if __name__ == "__main__":
    main()
