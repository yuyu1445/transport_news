from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import declarative_base
from modello_database.db import Base,engine

class incidenti_aerei(Base):
    __tablename__ = "incidenti_aerei"  # nome tabella nel DB


    id = Column(Integer, primary_key=True, index=True)
    tipo_di_vittima = Column(Date, nullable=False)
    paese = Column(String, nullable=True)
    anno = Column(Integer, nullable=True)
    numero = Column(Integer, nullable=True)


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("✅ Tabella 'incidenti_aerei' creata (o già esistente) nel database Docker!")