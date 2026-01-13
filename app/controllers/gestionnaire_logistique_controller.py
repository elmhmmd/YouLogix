from sqlalchemy.orm import Session
from app.models.user import GestionnaireLogistique
from app.schemas.user import GestionnaireLogistiqueCreate


def create_gestionnaire_logistique(db: Session, gestionnaire: GestionnaireLogistiqueCreate):
    db_gestionnaire = GestionnaireLogistique(
        nom=gestionnaire.nom,
        prenom=gestionnaire.prenom,
        email=gestionnaire.email,
        telephone=gestionnaire.telephone,
        adresse=gestionnaire.adresse
    )
    db.add(db_gestionnaire)
    db.commit()
    db.refresh(db_gestionnaire)
    return db_gestionnaire


def get_gestionnaire_logistique(db: Session, gestionnaire_id: int):
    return db.query(GestionnaireLogistique).filter(GestionnaireLogistique.id == gestionnaire_id).first()


def get_gestionnaires_logistiques(db: Session, skip: int = 0, limit: int = 100):
    return db.query(GestionnaireLogistique).offset(skip).limit(limit).all()


def update_gestionnaire_logistique(db: Session, gestionnaire_id: int, gestionnaire: GestionnaireLogistiqueCreate):
    db_gestionnaire = db.query(GestionnaireLogistique).filter(GestionnaireLogistique.id == gestionnaire_id).first()
    if db_gestionnaire:
        db_gestionnaire.nom = gestionnaire.nom
        db_gestionnaire.prenom = gestionnaire.prenom
        db_gestionnaire.email = gestionnaire.email
        db_gestionnaire.telephone = gestionnaire.telephone
        db_gestionnaire.adresse = gestionnaire.adresse
        db.commit()
        db.refresh(db_gestionnaire)
    return db_gestionnaire


def delete_gestionnaire_logistique(db: Session, gestionnaire_id: int):
    db_gestionnaire = db.query(GestionnaireLogistique).filter(GestionnaireLogistique.id == gestionnaire_id).first()
    if db_gestionnaire:
        db.delete(db_gestionnaire)
        db.commit()
        return True
    return False
