from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    type = Column(String(50))
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    telephone = Column(String(20), nullable=False)
    adresse = Column(String(255), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "user",
        "polymorphic_on": type,
    }


class ClientExpediteur(User):
    __tablename__ = "clients_expediteurs"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "client_expediteur",
    }


class Destinataire(User):
    __tablename__ = "destinataires"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "destinataire",
    }


class Livreur(User):
    __tablename__ = "livreurs"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    vehicule = Column(String(100), nullable=False)
    zoneAssignee_id = Column(Integer, ForeignKey("zones.id"), nullable=True)

    zoneAssignee = relationship("Zone", backref="livreurs")

    __mapper_args__ = {
        "polymorphic_identity": "livreur",
    }


class GestionnaireLogistique(User):
    __tablename__ = "gestionnaires_logistiques"

    id = Column(Integer, ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "gestionnaire_logistique",
    }
