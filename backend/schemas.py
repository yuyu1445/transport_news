from pydantic import BaseModel
from typing import Optional, List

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

    model_config = {"from_attributes": True}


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

    model_config = {"from_attributes": True}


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

    model_config = {"from_attributes": True}


class PaginatedIncidenteAereo(BaseModel):
    total: int
    page: int
    per_page: int
    items: List[IncidenteAereoOut]
