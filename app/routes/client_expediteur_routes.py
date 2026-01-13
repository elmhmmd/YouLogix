from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.user import ClientExpediteurCreate, ClientExpediteurResponse
from app.schemas.colis import ColisResponse
from app.controllers import client_expediteur_controller, colis_controller

router = APIRouter(prefix="/clients-expediteurs", tags=["clients-expediteurs"])


@router.post("/", response_model=ClientExpediteurResponse, status_code=201)
def create_client_expediteur(client: ClientExpediteurCreate, db: Session = Depends(get_db)):
    return client_expediteur_controller.create_client_expediteur(db=db, client=client)


@router.get("/", response_model=List[ClientExpediteurResponse])
def get_clients_expediteurs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return client_expediteur_controller.get_clients_expediteurs(db=db, skip=skip, limit=limit)


@router.get("/{client_id}", response_model=ClientExpediteurResponse)
def get_client_expediteur(client_id: int, db: Session = Depends(get_db)):
    client = client_expediteur_controller.get_client_expediteur(db=db, client_id=client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Client expéditeur not found")
    return client


@router.put("/{client_id}", response_model=ClientExpediteurResponse)
def update_client_expediteur(client_id: int, client: ClientExpediteurCreate, db: Session = Depends(get_db)):
    updated_client = client_expediteur_controller.update_client_expediteur(db=db, client_id=client_id, client=client)
    if updated_client is None:
        raise HTTPException(status_code=404, detail="Client expéditeur not found")
    return updated_client


@router.delete("/{client_id}", status_code=204)
def delete_client_expediteur(client_id: int, db: Session = Depends(get_db)):
    deleted = client_expediteur_controller.delete_client_expediteur(db=db, client_id=client_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Client expéditeur not found")


@router.get("/{client_id}/colis", response_model=List[ColisResponse])
def get_client_colis(client_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all parcels sent by this client"""
    return colis_controller.get_colis_by_client_expediteur(db=db, client_id=client_id, skip=skip, limit=limit)
