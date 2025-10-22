# backend/app/db.py
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Credenziali MySQL direttamente nel codice
MYSQL_USER = "TRANSPORT_NEWS_USER"
MYSQL_PASSWORD = quote_plus("DPALSEMSND2019@")
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = "3306"
MYSQL_DB = "TRANSPORT_NEWS_DB"

# URL di connessione
SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
# Crea engine SQLAlchemy
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True)

# Crea sessione per interagire con il DB
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base da cui ereditano tutti i modelli
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
       