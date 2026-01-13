from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.user import GestionnaireLogistiqueCreate, GestionnaireLogistiqueResponse
from app.controllers import gestionnaire_logistique_controller

router = APIRouter(prefix="/gestionnaires-logistiques", tags=["gestionnaires-logistiques"])


@router.post("/", response_model=GestionnaireLogistiqueResponse, status_code=201)
def create_gestionnaire_logistique(gestionnaire: GestionnaireLogistiqueCreate, db: Session = Depends(get_db)):
    return gestionnaire_logistique_controller.create_gestionnaire_logistique(db=db, gestionnaire=gestionnaire)


@router.get("/", response_model=List[GestionnaireLogistiqueResponse])
def get_gestionnaires_logistiques(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return gestionnaire_logistique_controller.get_gestionnaires_logistiques(db=db, skip=skip, limit=limit)


@router.get("/{gestionnaire_id}", response_model=GestionnaireLogistiqueResponse)
def get_gestionnaire_logistique(gestionnaire_id: int, db: Session = Depends(get_db)):
    gestionnaire = gestionnaire_logistique_controller.get_gestionnaire_logistique(db=db, gestionnaire_id=gestionnaire_id)
    if gestionnaire is None:
        raise HTTPException(status_code=404, detail="Gestionnaire logistique not found")
    return gestionnaire


@router.put("/{gestionnaire_id}", response_model=GestionnaireLogistiqueResponse)
def update_gestionnaire_logistique(gestionnaire_id: int, gestionnaire: GestionnaireLogistiqueCreate, db: Session = Depends(get_db)):
    updated_gestionnaire = gestionnaire_logistique_controller.update_gestionnaire_logistique(db=db, gestionnaire_id=gestionnaire_id, gestionnaire=gestionnaire)
    if updated_gestionnaire is None:
        raise HTTPException(status_code=404, detail="Gestionnaire logistique not found")
    return updated_gestionnaire


@router.delete("/{gestionnaire_id}", status_code=204)
def delete_gestionnaire_logistique(gestionnaire_id: int, db: Session = Depends(get_db)):
    deleted = gestionnaire_logistique_controller.delete_gestionnaire_logistique(db=db, gestionnaire_id=gestionnaire_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Gestionnaire logistique not found")
