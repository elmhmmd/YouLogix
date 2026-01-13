from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.schemas.zone import ZoneCreate, ZoneResponse
from app.controllers import zone_controller

router = APIRouter(prefix="/zones", tags=["zones"])


@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(zone: ZoneCreate, db: Session = Depends(get_db)):
    return zone_controller.create_zone(db=db, zone=zone)


@router.get("/", response_model=List[ZoneResponse])
def get_zones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    zones = zone_controller.get_zones(db=db, skip=skip, limit=limit)
    return zones


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    zone = zone_controller.get_zone(db=db, zone_id=zone_id)
    if zone is None:
        raise HTTPException(status_code=404, detail="Zone not found")
    return zone


@router.put("/{zone_id}", response_model=ZoneResponse)
def update_zone(zone_id: int, zone: ZoneCreate, db: Session = Depends(get_db)):
    updated_zone = zone_controller.update_zone(db=db, zone_id=zone_id, zone=zone)
    if updated_zone is None:
        raise HTTPException(status_code=404, detail="Zone not found")
    return updated_zone


@router.delete("/{zone_id}", status_code=204)
def delete_zone(zone_id: int, db: Session = Depends(get_db)):
    deleted = zone_controller.delete_zone(db=db, zone_id=zone_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Zone not found")
