from io import StringIO
import pandas as pd
import requests
import mysql.connector

# === 1. URL Eurostat ===
url = (
    "https://ec.europa.eu/eurostat/api/dissemination/sdmx/3.0/data/dataflow/ESTAT/rail_ac_catnmbr$defaultview/1.0?compress=false&format=tsv&returnData=ALL"
)
# === 2. Scarica dati da Eurostat ===
response = requests.get(url)
text = response.text

print("📄 Prime righe del file:")
print(text)  # utile per capire il formato

# === 3. Leggi CSV con separatore auto-detect ===
try:
    data = pd.read_csv(StringIO(text), sep='\t', comment='#', engine='python',)
except Exception:
    print("⚠️ Problema con ';' — riprovo con ',' ...")
    data = pd.read_csv(StringIO(text), sep=',', comment='#', skip_blank_lines=True, engine='python',)

print("✅ CSV caricato con successo!")
print(data.columns.tolist())
print(data.head())


# === 4. Connessione a MySQL (Docker) ===
conn = mysql.connector.connect(
    host="localhost",     # se sei in Docker, usa il nome del container MySQL
    port=3306,
    user="root",
    password="DPALSEMSND2019@",
    database="TRANSPORT_NEWS_DB"
)
cursor = conn.cursor()

# === 5. Crea tabella se non esiste ===
# (puoi adattare i tipi di colonna in base al contenuto del CSV)
cursor.execute("""
CREATE TABLE IF NOT EXISTS eurostat_rail_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    time VARCHAR(20),
    geo VARCHAR(20),
    variable VARCHAR(255),
    value FLOAT
)
""")

# === 6. Inserisci dati nel DB ===
# ⚠️ Prima controlla i nomi delle colonne del tuo CSV
print("🧾 Colonne trovate:", list(data.columns))

# Adattiamo ai nomi reali del dataset (esempio generico)
insert_count = 0

for _, row in data.iterrows():
    try:
        # Prendi i valori, se non ci sono metti un default
        time_val = str(row.get('TIME_PERIOD', ''))
        geo_val = str(row.get('geo', ''))
        var_val = str(row.get('indicator', ''))
        value_val =float (row.get('OBS_VALUE', 0))
        
        # Inserimento nel DB
        cursor.execute("""
            INSERT INTO eurostat_rail_data (time, geo, variable, value)
            VALUES (%s, %s, %s, %s)
        """, (time_val, geo_val, var_val, value_val))
        insert_count += 1

    except Exception as e:
        # Stampa errore ma continua con la riga successiva
        print(f"⚠️ Riga saltata a causa di errore: {e}")
        continue

conn.commit()
cursor.close()
conn.close()

print("✅ Dati inseriti nel database con successo!")
