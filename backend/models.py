from sqlalchemy import Column, Integer, String, Date
from backend.db import Base

class incidenti_aerei(Base):
    __tablename__ = "incidenti_aerei"

    id = Column(Integer, primary_key=True, index=True)
    tipo_di_vittima = Column(String(100), nullable=True)
    paese = Column(String(100), nullable=True)
    anno= Column(Date, nullable=True)
    numero = Column(String(100), nullable=True)  


class incidenti_ferroviari(Base):
    __tablename__ = "incidenti_ferroviari"

    id = Column(Integer, primary_key=True, index=True)
    tipo_incidente = Column(String(100), nullable=True)
    paese = Column(String(100), nullable=True)
    anno= Column(Date, nullable=True)
    numero = Column(String(100), nullable=True)  


class incidenti_marittimi(Base):
    __tablename__ = "incidenti_marittimi"

    id = Column(Integer, primary_key=True, index=True)
    tipo_di_vittima = Column(String(100), nullable=True)
    paese = Column(String(100), nullable=True)
    anno= Column(Date, nullable=True)
    numero = Column(String(100), nullable=True)  