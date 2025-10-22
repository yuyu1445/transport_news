from pydantic import BaseModel
from datetime import date

class aereiBase(BaseModel):
    paese: str
    tipo_di_vittima: str
    numero: str
    anno: date

class aereiCreate(aereiBase):
    pass

class incidenti_aerei(aereiBase):
    id: int

    class Config:
        from_attributes = True

class treniBase(BaseModel):
    paese: str
    tipo_incidente: str
    numero: str
    anno: date

class treniCreate(treniBase):
    pass

class incidenti_ferroviari(treniBase):
    id: int

    class Config:
        from_attributes = True

class naveBase(BaseModel):
    paese: str
    tipo_di_vittima: str
    numero: str
    anno: date

class naveCreate(naveBase):
    pass

class incidenti_marittimi(naveBase):
    id: int

    class Config:
        from_attributes = True        