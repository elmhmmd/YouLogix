from pydantic import BaseModel


class ZoneBase(BaseModel):
    nom: str
    codePostal: str


class ZoneCreate(ZoneBase):
    pass


class ZoneResponse(ZoneBase):
    id: int

    class Config:
        from_attributes = True
