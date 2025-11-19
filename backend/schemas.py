from pydantic import BaseModel
from typing import Optional


# ================================
# 🚆 INCIDENTE FERROVIARIO
# ================================

class IncidenteFerroviarioBase(BaseModel):
    tipo_di_incidente: str
    paese: str
    anno: int
    numero: int


class IncidenteFerroviarioCreate(IncidenteFerroviarioBase):
    pass


class IncidenteFerroviarioUpdate(BaseModel):
    tipo_di_incidente: Optional[str] = None
    paese: Optional[str] = None
    anno: Optional[int] = None
    numero: Optional[int] = None


class IncidenteFerroviarioOut(IncidenteFerroviarioBase):
    id: int

    class Config:
        orm_mode = True



# ================================
# 🚢 INCIDENTE MARITTIMO
# ================================

class IncidenteMarittimoBase(BaseModel):
    tipo_di_vittima: str
    paese: str
    anno: int
    numero: int


class IncidenteMarittimoCreate(IncidenteMarittimoBase):
    pass


class IncidenteMarittimoUpdate(BaseModel):
    tipo_di_vittima: Optional[str] = None
    paese: Optional[str] = None
    anno: Optional[int] = None
    numero: Optional[int] = None


class IncidenteMarittimoOut(IncidenteMarittimoBase):
    id: int

    class Config:
        orm_mode = True



# ================================
# ✈️ INCIDENTE AEREO
# ================================

class IncidenteAereoBase(BaseModel):
    tipo_di_vittima: str
    paese: str
    anno: int
    numero: int


class IncidenteAereoCreate(IncidenteAereoBase):
    pass


class IncidenteAereoUpdate(BaseModel):
    tipo_di_vittima: Optional[str] = None
    paese: Optional[str] = None
    anno: Optional[int] = None
    numero: Optional[int] = None


class IncidenteAereoOut(IncidenteAereoBase):
    id: int

    class Config:
        orm_mode = True
