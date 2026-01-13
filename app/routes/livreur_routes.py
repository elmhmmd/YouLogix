from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.user import LivreurCreate, LivreurResponse
from app.controllers import livreur_controller

router = APIRouter(prefix="/livreurs", tags=["livreurs"])


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(livreur: LivreurCreate, db: Session = Depends(get_db)):
    return livreur_controller.create_livreur(db=db, livreur=livreur)


@router.get("/", response_model=List[LivreurResponse])
def get_livreurs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return livreur_controller.get_livreurs(db=db, skip=skip, limit=limit)


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, db: Session = Depends(get_db)):
    livreur = livreur_controller.get_livreur(db=db, livreur_id=livreur_id)
    if livreur is None:
        raise HTTPException(status_code=404, detail="Livreur not found")
    return livreur


@router.put("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(livreur_id: int, livreur: LivreurCreate, db: Session = Depends(get_db)):
    updated_livreur = livreur_controller.update_livreur(db=db, livreur_id=livreur_id, livreur=livreur)
    if updated_livreur is None:
        raise HTTPException(status_code=404, detail="Livreur not found")
    return updated_livreur


@router.delete("/{livreur_id}", status_code=204)
def delete_livreur(livreur_id: int, db: Session = Depends(get_db)):
    deleted = livreur_controller.delete_livreur(db=db, livreur_id=livreur_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Livreur not found")
