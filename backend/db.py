import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Read DB settings from env, with defaults matching docker-compose
MYSQL_USER = os.getenv("DB_USER", "TRANSPORT_NEWS_USER")
MYSQL_PASSWORD = os.getenv("DB_PASSWORD", "DPALSEMSND2019@")
MYSQL_HOST = os.getenv("DB_HOST", "database")
MYSQL_PORT = os.getenv("DB_PORT", "3306")
MYSQL_DB = os.getenv("DB_NAME", "TRANSPORT_NEWS_DB")

# URL-escape password in case it contains special chars
escaped_password = quote_plus(MYSQL_PASSWORD)
SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:{escaped_password}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
)

print(f"Connessione a: {SQLALCHEMY_DATABASE_URL}")

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
