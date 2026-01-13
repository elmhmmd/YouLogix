from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.user import DestinataireCreate, DestinataireResponse
from app.schemas.colis import ColisResponse
from app.controllers import destinataire_controller, colis_controller

router = APIRouter(prefix="/destinataires", tags=["destinataires"])


@router.post("/", response_model=DestinataireResponse, status_code=201)
def create_destinataire(destinataire: DestinataireCreate, db: Session = Depends(get_db)):
    return destinataire_controller.create_destinataire(db=db, destinataire=destinataire)


@router.get("/", response_model=List[DestinataireResponse])
def get_destinataires(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return destinataire_controller.get_destinataires(db=db, skip=skip, limit=limit)


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    destinataire = destinataire_controller.get_destinataire(db=db, destinataire_id=destinataire_id)
    if destinataire is None:
        raise HTTPException(status_code=404, detail="Destinataire not found")
    return destinataire


@router.put("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(destinataire_id: int, destinataire: DestinataireCreate, db: Session = Depends(get_db)):
    updated_destinataire = destinataire_controller.update_destinataire(db=db, destinataire_id=destinataire_id, destinataire=destinataire)
    if updated_destinataire is None:
        raise HTTPException(status_code=404, detail="Destinataire not found")
    return updated_destinataire


@router.delete("/{destinataire_id}", status_code=204)
def delete_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    deleted = destinataire_controller.delete_destinataire(db=db, destinataire_id=destinataire_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Destinataire not found")


@router.get("/{destinataire_id}/colis", response_model=List[ColisResponse])
def get_destinataire_colis(destinataire_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all parcels destined for this recipient"""
    return colis_controller.get_colis_by_destinataire(db=db, destinataire_id=destinataire_id, skip=skip, limit=limit)
