from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import mysql.connector
from mysql.connector import Error
import urllib.parse

app = FastAPI()

# Abilita richieste dal frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in produzione, specifica il dominio del frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Funzione di connessione a MySQL
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="TRANSPORT_NEWS_USER",
            password="DPALSEMSND2019@",
            database="TRANSPORT_NEWS_DB"
        )
        password_encoded = urllib.parse.quote_plus(password)
        conn_str = f"mysql+pymysql://{user}:{password_encoded}@{host}:{port}/{dbname}"
        print(f"Connessione a: {conn_str}")

        
        return conn
    except Error as e:
        print("Errore di connessione:", e)
        raise HTTPException(status_code=500, detail="Errore connessione DB")

