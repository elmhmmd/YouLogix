from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.config.database import Base


class HistoriqueStatut(Base):
    __tablename__ = "historique_statuts"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    idColis = Column(Integer, ForeignKey("colis.id"), nullable=False)
    ancienStatut = Column(String(50), nullable=True)
    nouveauStatut = Column(String(50), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    idLivreur = Column(Integer, ForeignKey("livreurs.id"), nullable=True)

    colis = relationship("Colis", backref="historique_statuts", foreign_keys=[idColis])
    livreur = relationship("Livreur", backref="historique_statuts", foreign_keys=[idLivreur])
