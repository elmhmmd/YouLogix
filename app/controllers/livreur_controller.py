from sqlalchemy.orm import Session
from app.models.user import Livreur
from app.schemas.user import LivreurCreate


def create_livreur(db: Session, livreur: LivreurCreate):
    db_livreur = Livreur(
        nom=livreur.nom,
        prenom=livreur.prenom,
        email=livreur.email,
        telephone=livreur.telephone,
        adresse=livreur.adresse,
        vehicule=livreur.vehicule,
        zoneAssignee_id=livreur.zoneAssignee_id
    )
    db.add(db_livreur)
    db.commit()
    db.refresh(db_livreur)
    return db_livreur


def get_livreur(db: Session, livreur_id: int):
    return db.query(Livreur).filter(Livreur.id == livreur_id).first()


def get_livreurs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Livreur).offset(skip).limit(limit).all()


def update_livreur(db: Session, livreur_id: int, livreur: LivreurCreate):
    db_livreur = db.query(Livreur).filter(Livreur.id == livreur_id).first()
    if db_livreur:
        db_livreur.nom = livreur.nom
        db_livreur.prenom = livreur.prenom
        db_livreur.email = livreur.email
        db_livreur.telephone = livreur.telephone
        db_livreur.adresse = livreur.adresse
        db_livreur.vehicule = livreur.vehicule
        db_livreur.zoneAssignee_id = livreur.zoneAssignee_id
        db.commit()
        db.refresh(db_livreur)
    return db_livreur


def delete_livreur(db: Session, livreur_id: int):
    db_livreur = db.query(Livreur).filter(Livreur.id == livreur_id).first()
    if db_livreur:
        db.delete(db_livreur)
        db.commit()
        return True
    return False
