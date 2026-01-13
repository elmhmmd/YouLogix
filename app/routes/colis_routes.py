from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.config.database import get_db
from app.schemas.colis import ColisCreate, ColisResponse, ColisUpdate, ColisAssign
from app.models.colis import StatutColis
from app.controllers import colis_controller

router = APIRouter(prefix="/colis", tags=["colis"])


@router.post("/", response_model=ColisResponse, status_code=201)
def create_colis(colis: ColisCreate, db: Session = Depends(get_db)):
    return colis_controller.create_colis(db=db, colis=colis)


@router.get("/", response_model=List[ColisResponse])
def get_all_colis(
    skip: int = 0,
    limit: int = 100,
    statut: Optional[str] = Query(None),
    zone_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    return colis_controller.get_all_colis(db=db, skip=skip, limit=limit, statut=statut, zone_id=zone_id)


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(colis_id: int, db: Session = Depends(get_db)):
    colis = colis_controller.get_colis(db=db, colis_id=colis_id)
    if colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return colis


@router.put("/{colis_id}", response_model=ColisResponse)
def update_colis(colis_id: int, colis: ColisUpdate, db: Session = Depends(get_db)):
    updated_colis = colis_controller.update_colis(db=db, colis_id=colis_id, colis=colis)
    if updated_colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return updated_colis


@router.delete("/{colis_id}", status_code=204)
def delete_colis(colis_id: int, db: Session = Depends(get_db)):
    deleted = colis_controller.delete_colis(db=db, colis_id=colis_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Colis not found")


@router.put("/{colis_id}/assign", response_model=ColisResponse)
def assign_colis_to_livreur(colis_id: int, assign_data: ColisAssign, db: Session = Depends(get_db)):
    colis = colis_controller.assign_colis_to_livreur(db=db, colis_id=colis_id, livreur_id=assign_data.idLivreur)
    if colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return colis


@router.put("/{colis_id}/statut", response_model=ColisResponse)
def update_colis_statut(colis_id: int, statut: StatutColis, db: Session = Depends(get_db)):
    colis = colis_controller.update_colis_statut(db=db, colis_id=colis_id, statut=statut)
    if colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return colis
