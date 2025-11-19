import pandas as pd
from sqlalchemy.orm import Session
from db import engine, Base
from modello import IncidenteMarittimo


def crea_tabella():
    """Crea la tabella incidenti_marittimi nel database."""
    print("🔧 Creazione tabella incidenti_marittimi...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tabella creata!")


def importa_csv():
    csv_file = "tran_sf_marves.csv"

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
        'Type of victim': 'tipo_di_vittima',
        'c_regis': 'paese',
        'TIME_PERIOD': 'anno',
        'OBS_VALUE': 'numero'
    }

    missing_cols = [col for col in column_map if col not in df.columns]
    if missing_cols:
        print(f"⚠️ Attenzione! Colonne mancanti nel CSV: {missing_cols}")
        return

    df = df.rename(columns=column_map)
    df = df[['tipo_di_vittima', 'paese', 'anno', 'numero']]

    print("📄 Anteprima dati convertiti:")
    print(df.head())

    # ===============================
    # 3) INSERIMENTO RECORD NEL DATABASE
    # ===============================
    session = Session(bind=engine)

    try:
        print("🚀 Inserimento dati nella tabella incidenti_marittimi...")

        for _, row in df.iterrows():
            record = IncidenteMarittimo(
                tipo_di_vittima=row["tipo_di_vittima"],
                paese=row["paese"],
                anno=int(row["anno"]),
                numero=int(row["numero"]) if pd.notna(row["numero"]) else 0
            )
            session.add(record)

        session.commit()
        print("✅ Inserimento completato con successo!")

    except Exception as e:
        session.rollback()
        print(f"❌ Errore durante l'inserimento dei dati: {e}")

    finally:
        session.close()


def main():
    crea_tabella()
    importa_csv()


if __name__ == "__main__":
    main()
