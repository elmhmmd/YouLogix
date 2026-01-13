from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class HistoriqueStatutBase(BaseModel):
    idColis: int
    ancienStatut: Optional[str] = None
    nouveauStatut: str
    idLivreur: Optional[int] = None


class HistoriqueStatutCreate(HistoriqueStatutBase):
    pass


class HistoriqueStatutResponse(HistoriqueStatutBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True
