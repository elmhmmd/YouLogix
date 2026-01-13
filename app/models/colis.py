from sqlalchemy import Column, Integer, String, Float, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base
import enum


class StatutColis(str, enum.Enum):
    CREE = "créé"
    COLLECTE = "collecté"
    EN_STOCK = "en stock"
    EN_TRANSIT = "en transit"
    LIVRE = "livré"


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    description = Column(String(255), nullable=False)
    poids = Column(Float, nullable=False)
    statut = Column(Enum(StatutColis), nullable=False, default=StatutColis.CREE)
    villeDestination = Column(String(100), nullable=False)

    idLivreur = Column(Integer, ForeignKey("livreurs.id"), nullable=True)
    idClientExpediteur = Column(Integer, ForeignKey("clients_expediteurs.id"), nullable=False)
    idDestinataire = Column(Integer, ForeignKey("destinataires.id"), nullable=False)
    idZone = Column(Integer, ForeignKey("zones.id"), nullable=False)

    livreur = relationship("Livreur", backref="colis_assignes", foreign_keys=[idLivreur])
    clientExpediteur = relationship("ClientExpediteur", backref="colis_envoyes", foreign_keys=[idClientExpediteur])
    destinataire = relationship("Destinataire", backref="colis_recus", foreign_keys=[idDestinataire])
    zone = relationship("Zone", backref="colis", foreign_keys=[idZone])
