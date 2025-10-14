import mysql.connector
import pandas as pd

# Legge il CSV
df = pd.read_csv('file.csv')

# Connessione al DB
conn = mysql.connector.connect(
    host="localhost",     # se sei in Docker, usa il nome del container MySQL
    port=3306,
    user="root",
    password="DPALSEMSND2019@",
    database="TRANSPORT_NEWS_DB"
)
cursor = conn.cursor()

# Crea tabella
cursor.execute('''
CREATE TABLE IF NOT EXISTS Incidenti (
    paesi INTEGER PRIMARY KEY,
    incidenti TEXT,
    tipo_di_incidente TEXT
    anno TEXT           
)
''')

# Inserisce i dati
for _, row in df.iterrows():
    cursor.execute('INSERT INTO testi (paesi, incidenti, tipo_di_incidente,anno) VALUES (?, ?, ?, ?)',
                   (row['paesi'], row['incidenti'], row['tipo_di_incidente'], row['anno']))

conn.commit()
conn.close()
