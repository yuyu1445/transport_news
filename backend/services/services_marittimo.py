import pandas as pd
from sqlalchemy import create_engine
import urllib.parse

def main():

    csv_file = "tran_sf_marves.csv"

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
        'c_regis': 'paese',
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
        df_finale.to_sql('incidenti_marittimi', con=engine, if_exists='append', index=False)
        print("Dati inseriti con successo nella tabella 'incidenti_marittimi'")
    except Exception as e:
        print(f"Errore durante l'inserimento dei dati: {e}")

if __name__ == "__main__":
        main()

