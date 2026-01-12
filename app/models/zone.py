from sqlalchemy import Column, Integer, String
from app.config.database import Base


class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    codePostal = Column(String(20), nullable=False)
