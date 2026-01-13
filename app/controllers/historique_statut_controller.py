from sqlalchemy.orm import Session
from app.models.historique_statut import HistoriqueStatut
from app.schemas.historique_statut import HistoriqueStatutCreate
from typing import Optional


def create_historique_statut(db: Session, historique: HistoriqueStatutCreate):
    db_historique = HistoriqueStatut(
        idColis=historique.idColis,
        ancienStatut=historique.ancienStatut,
        nouveauStatut=historique.nouveauStatut,
        idLivreur=historique.idLivreur
    )
    db.add(db_historique)
    db.commit()
    db.refresh(db_historique)
    return db_historique


def get_historique_statut(db: Session, historique_id: int):
    return db.query(HistoriqueStatut).filter(HistoriqueStatut.id == historique_id).first()


def get_historique_by_colis(db: Session, colis_id: int):
    return db.query(HistoriqueStatut).filter(HistoriqueStatut.idColis == colis_id).order_by(HistoriqueStatut.timestamp.desc()).all()


def get_all_historiques(db: Session, skip: int = 0, limit: int = 100):
    return db.query(HistoriqueStatut).order_by(HistoriqueStatut.timestamp.desc()).offset(skip).limit(limit).all()
