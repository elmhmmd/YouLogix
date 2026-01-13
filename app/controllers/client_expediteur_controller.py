from sqlalchemy.orm import Session
from app.models.user import ClientExpediteur
from app.schemas.user import ClientExpediteurCreate


def create_client_expediteur(db: Session, client: ClientExpediteurCreate):
    db_client = ClientExpediteur(
        nom=client.nom,
        prenom=client.prenom,
        email=client.email,
        telephone=client.telephone,
        adresse=client.adresse
    )
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def get_client_expediteur(db: Session, client_id: int):
    return db.query(ClientExpediteur).filter(ClientExpediteur.id == client_id).first()


def get_clients_expediteurs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ClientExpediteur).offset(skip).limit(limit).all()


def update_client_expediteur(db: Session, client_id: int, client: ClientExpediteurCreate):
    db_client = db.query(ClientExpediteur).filter(ClientExpediteur.id == client_id).first()
    if db_client:
        db_client.nom = client.nom
        db_client.prenom = client.prenom
        db_client.email = client.email
        db_client.telephone = client.telephone
        db_client.adresse = client.adresse
        db.commit()
        db.refresh(db_client)
    return db_client


def delete_client_expediteur(db: Session, client_id: int):
    db_client = db.query(ClientExpediteur).filter(ClientExpediteur.id == client_id).first()
    if db_client:
        db.delete(db_client)
        db.commit()
        return True
    return False
