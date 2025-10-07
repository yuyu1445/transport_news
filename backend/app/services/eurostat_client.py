# eurostat_client.py
import eurostat
import pandas as pd
from sqlalchemy import create_engine
from db import engine  # importa l'engine del DB del tuo backend

def import_transport_data(dataset_code: str = "demo_mlexpec"):
    df = eurostat.get_data_df(dataset_code, flags=False)
    print(f"Scaricati {len(df)} record da Eurostat per {dataset_code}")

    # Pulizia base e salvataggio
    df_clean = df.dropna()
    df_clean.to_sql("eurostat_transport", engine, if_exists="replace", index=False)
    print("✅ Dati salvati nel database (tabella eurostat_transport)")

if __name__ == "__main__":
    import_transport_data()