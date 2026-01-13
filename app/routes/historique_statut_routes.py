from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.historique_statut import HistoriqueStatutCreate, HistoriqueStatutResponse
from app.controllers import historique_statut_controller

router = APIRouter(prefix="/historique-statuts", tags=["historique-statuts"])


@router.post("/", response_model=HistoriqueStatutResponse, status_code=201)
def create_historique_statut(historique: HistoriqueStatutCreate, db: Session = Depends(get_db)):
    return historique_statut_controller.create_historique_statut(db=db, historique=historique)


@router.get("/", response_model=List[HistoriqueStatutResponse])
def get_all_historiques(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return historique_statut_controller.get_all_historiques(db=db, skip=skip, limit=limit)


@router.get("/{historique_id}", response_model=HistoriqueStatutResponse)
def get_historique_statut(historique_id: int, db: Session = Depends(get_db)):
    historique = historique_statut_controller.get_historique_statut(db=db, historique_id=historique_id)
    if historique is None:
        raise HTTPException(status_code=404, detail="Historique statut not found")
    return historique


@router.get("/colis/{colis_id}", response_model=List[HistoriqueStatutResponse])
def get_historique_by_colis(colis_id: int, db: Session = Depends(get_db)):
    return historique_statut_controller.get_historique_by_colis(db=db, colis_id=colis_id)
