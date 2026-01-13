from sqlalchemy.orm import Session
from app.models.user import Destinataire
from app.schemas.user import DestinataireCreate


def create_destinataire(db: Session, destinataire: DestinataireCreate):
    db_destinataire = Destinataire(
        nom=destinataire.nom,
        prenom=destinataire.prenom,
        email=destinataire.email,
        telephone=destinataire.telephone,
        adresse=destinataire.adresse
    )
    db.add(db_destinataire)
    db.commit()
    db.refresh(db_destinataire)
    return db_destinataire


def get_destinataire(db: Session, destinataire_id: int):
    return db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()


def get_destinataires(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Destinataire).offset(skip).limit(limit).all()


def update_destinataire(db: Session, destinataire_id: int, destinataire: DestinataireCreate):
    db_destinataire = db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()
    if db_destinataire:
        db_destinataire.nom = destinataire.nom
        db_destinataire.prenom = destinataire.prenom
        db_destinataire.email = destinataire.email
        db_destinataire.telephone = destinataire.telephone
        db_destinataire.adresse = destinataire.adresse
        db.commit()
        db.refresh(db_destinataire)
    return db_destinataire


def delete_destinataire(db: Session, destinataire_id: int):
    db_destinataire = db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()
    if db_destinataire:
        db.delete(db_destinataire)
        db.commit()
        return True
    return False
