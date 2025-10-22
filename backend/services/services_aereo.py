import pandas as pd
from sqlalchemy import create_engine
import urllib.parse
from sqlalchemy.orm import Session
from backend.models import incidenti_aerei



def main():

    csv_file = "tran_sf_aviaaw.csv"

    try:
        with open(csv_file, 'r', encoding='latin1', errors='ignore') as f:
            df = pd.read_csv(f)
    except Exception as e:
          print(f"Errore nel leggere il file CSV: {e}")
          return
    
    print("Colonne nel CSV:")
    print(df.columns.tolist())

    column_map = {
        'Type of victim': 'tipo_di_vittima',
        'geo': 'paese',
        'TIME_PERIOD': 'anno',
        'OBS_VALUE': 'numero'
    }

    missing_cols = [col for col in column_map if col not in df.columns]
    if missing_cols:
        print(f"Attenzione: le seguenti colonne sono assenti nel CSV: {missing_cols}")
        

    df_renamed = df.rename(columns=column_map)
    df_finale = df_renamed[['tipo_di_vittima', 'paese', 'anno', 'numero']]

    user = 'TRANSPORT_NEWS_USER'
    password = 'DPALSEMSND2019@'
    host = 'localhost'
    port = 3306
    dbname = 'TRANSPORT_NEWS_DB'

    password_encoded = urllib.parse.quote_plus(password)
    conn_str = f"mysql+pymysql://{user}:{password_encoded}@{host}:{port}/{dbname}"
    print(f"Connessione a: {conn_str}")

    try:
        engine = create_engine(conn_str)
        print("Successo create engine")
    except Exception as e:
        print(f"Errore creando l'engine SQLAlchemy: {e}")
        return

     # Prova inserimento da pandas to_sql
    try:
        df_finale.to_sql('incidenti_aerei', con=engine, if_exists='append', index=False)
        print("Dati inseriti con successo nella tabella 'incidenti_aerei'")
    except Exception as e:
        print(f"Errore durante l'inserimento dei dati: {e}")

def get_all_aereo(db: Session):
    """Restituisce tutti i record della tabella incidenti_aerei."""
    return db.query(incidenti_aerei).all()


from datetime import datetime

def aereiCreate(aereo_data, db: Session):
    # Se 'anno' è una stringa, convertirla in datetime.date
    if isinstance(aereo_data, dict):
        anno_val = aereo_data.get("anno")
        if isinstance(anno_val, str):
            anno_val = datetime.strptime(anno_val, "%Y-%m-%d").date()
        nuovo_aereo = incidenti_aerei(
            numero=aereo_data["numero"],
            tipo_di_vittima=aereo_data.get("tipo_di_vittima"),
            paese=aereo_data.get("paese"),
            anno=anno_val
        )
    else:
        anno_val = aereo_data.anno
        if isinstance(anno_val, str):
            anno_val = datetime.strptime(anno_val, "%Y-%m-%d").date()
        nuovo_aereo = incidenti_aerei(
            numero=aereo_data.numero,
            tipo_di_vittima=aereo_data.tipo_di_vittima,
            paese=aereo_data.paese,
            anno=anno_val
        )

    db.add(nuovo_aereo)
    db.commit()
    db.refresh(nuovo_aereo)
    return nuovo_aereo


if __name__ == "__main__":
        main()

