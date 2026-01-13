from sqlalchemy.orm import Session
from app.models.zone import Zone
from app.schemas.zone import ZoneCreate


def create_zone(db: Session, zone: ZoneCreate):
    db_zone = Zone(nom=zone.nom, codePostal=zone.codePostal)
    db.add(db_zone)
    db.commit()
    db.refresh(db_zone)
    return db_zone


def get_zone(db: Session, zone_id: int):
    return db.query(Zone).filter(Zone.id == zone_id).first()


def get_zones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Zone).offset(skip).limit(limit).all()


def update_zone(db: Session, zone_id: int, zone: ZoneCreate):
    db_zone = db.query(Zone).filter(Zone.id == zone_id).first()
    if db_zone:
        db_zone.nom = zone.nom
        db_zone.codePostal = zone.codePostal
        db.commit()
        db.refresh(db_zone)
    return db_zone


def delete_zone(db: Session, zone_id: int):
    db_zone = db.query(Zone).filter(Zone.id == zone_id).first()
    if db_zone:
        db.delete(db_zone)
        db.commit()
        return True
    return False
