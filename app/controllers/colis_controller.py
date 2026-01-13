from sqlalchemy.orm import Session
from app.models.colis import Colis, StatutColis
from app.schemas.colis import ColisCreate, ColisUpdate
from typing import Optional


def create_colis(db: Session, colis: ColisCreate):
    db_colis = Colis(
        description=colis.description,
        poids=colis.poids,
        villeDestination=colis.villeDestination,
        idClientExpediteur=colis.idClientExpediteur,
        idDestinataire=colis.idDestinataire,
        idZone=colis.idZone,
        statut=StatutColis.CREE
    )
    db.add(db_colis)
    db.commit()
    db.refresh(db_colis)
    return db_colis


def get_colis(db: Session, colis_id: int):
    return db.query(Colis).filter(Colis.id == colis_id).first()


def get_all_colis(db: Session, skip: int = 0, limit: int = 100, statut: Optional[str] = None, zone_id: Optional[int] = None):
    query = db.query(Colis)

    if statut:
        query = query.filter(Colis.statut == statut)

    if zone_id:
        query = query.filter(Colis.idZone == zone_id)

    return query.offset(skip).limit(limit).all()


def update_colis(db: Session, colis_id: int, colis: ColisUpdate):
    db_colis = db.query(Colis).filter(Colis.id == colis_id).first()
    if db_colis:
        update_data = colis.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_colis, field, value)
        db.commit()
        db.refresh(db_colis)
    return db_colis


def delete_colis(db: Session, colis_id: int):
    db_colis = db.query(Colis).filter(Colis.id == colis_id).first()
    if db_colis:
        db.delete(db_colis)
        db.commit()
        return True
    return False


def assign_colis_to_livreur(db: Session, colis_id: int, livreur_id: int):
    db_colis = db.query(Colis).filter(Colis.id == colis_id).first()
    if db_colis:
        db_colis.idLivreur = livreur_id
        db.commit()
        db.refresh(db_colis)
    return db_colis


def update_colis_statut(db: Session, colis_id: int, statut: StatutColis):
    db_colis = db.query(Colis).filter(Colis.id == colis_id).first()
    if db_colis:
        db_colis.statut = statut
        db.commit()
        db.refresh(db_colis)
    return db_colis


def get_colis_by_client_expediteur(db: Session, client_id: int, skip: int = 0, limit: int = 100):
    return db.query(Colis).filter(Colis.idClientExpediteur == client_id).offset(skip).limit(limit).all()


def get_colis_by_destinataire(db: Session, destinataire_id: int, skip: int = 0, limit: int = 100):
    return db.query(Colis).filter(Colis.idDestinataire == destinataire_id).offset(skip).limit(limit).all()


def get_colis_by_livreur(db: Session, livreur_id: int, skip: int = 0, limit: int = 100):
    return db.query(Colis).filter(Colis.idLivreur == livreur_id).offset(skip).limit(limit).all()
