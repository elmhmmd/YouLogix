from pydantic import BaseModel
from typing import Optional
from app.models.colis import StatutColis


class ColisBase(BaseModel):
    description: str
    poids: float
    villeDestination: str
    idClientExpediteur: int
    idDestinataire: int
    idZone: int


class ColisCreate(ColisBase):
    pass


class ColisUpdate(BaseModel):
    description: Optional[str] = None
    poids: Optional[float] = None
    statut: Optional[StatutColis] = None
    villeDestination: Optional[str] = None
    idLivreur: Optional[int] = None
    idClientExpediteur: Optional[int] = None
    idDestinataire: Optional[int] = None
    idZone: Optional[int] = None


class ColisResponse(ColisBase):
    id: int
    statut: StatutColis
    idLivreur: Optional[int] = None

    class Config:
        from_attributes = True


class ColisAssign(BaseModel):
    idLivreur: int
