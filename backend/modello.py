from sqlalchemy import Column, Integer, String, Date, ForeignKey
from backend.db import Base


class IncidenteFerroviario(Base):
    __tablename__ = "incidenti_ferroviari"

    id = Column(Integer, primary_key=True, index=True)
    tipo_di_incidente = Column(String(100), nullable=False)
    paese = Column(String(100), nullable=False)  # oppure un ForeignKey verso Country.name o Country.id
    anno = Column(Integer, nullable=False)
    numero = Column(Integer, nullable=False)


class IncidenteMarittimo(Base):
    __tablename__ = "incidenti_marittimi"

    id = Column(Integer, primary_key=True, index=True)
    tipo_di_vittima = Column(String(100), nullable=False)
    paese = Column(String(100), nullable=False)
    anno = Column(Integer, nullable=False)
    numero = Column(Integer, nullable=False)


class IncidenteAereo(Base):
    __tablename__ = "incidenti_aerei"

    id = Column(Integer, primary_key=True, index=True)
    tipo_di_vittima = Column(String(100), nullable=False)
    paese = Column(String(100), nullable=False)
    anno = Column(Integer, nullable=False)
    numero = Column(Integer, nullable=False)
