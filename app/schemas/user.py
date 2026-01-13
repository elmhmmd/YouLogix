from pydantic import BaseModel, EmailStr
from typing import Optional


class UserBase(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    telephone: str
    adresse: str


class ClientExpediteurCreate(UserBase):
    pass


class ClientExpediteurResponse(UserBase):
    id: int
    type: str

    class Config:
        from_attributes = True


class DestinataireCreate(UserBase):
    pass


class DestinataireResponse(UserBase):
    id: int
    type: str

    class Config:
        from_attributes = True


class LivreurCreate(UserBase):
    vehicule: str
    zoneAssignee_id: Optional[int] = None


class LivreurResponse(UserBase):
    id: int
    type: str
    vehicule: str
    zoneAssignee_id: Optional[int] = None

    class Config:
        from_attributes = True


class GestionnaireLogistiqueCreate(UserBase):
    pass


class GestionnaireLogistiqueResponse(UserBase):
    id: int
    type: str

    class Config:
        from_attributes = True
