from sqlalchemy.orm import Session
from . import models, schemas

def create_resource(db: Session, resource: schemas.ResourceCreate):
    db_resource = models.Resource(**resource.model_dump())
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource

def create_reservation(db: Session, reservation: schemas.ReservationCreate):
    if reservation.start_time >= reservation.end_time:
        return {"error": "زمان شروع باید قبل از زمان پایان باشد."}

    resource = db.query(models.Resource).filter(models.Resource.id == reservation.resource_id).first()
    if not resource:
        return {"error": "منبع مورد نظر یافت نشد."}

    overlapping = db.query(models.Reservation).with_for_update().filter(
        models.Reservation.resource_id == reservation.resource_id,
        models.Reservation.start_time < reservation.end_time,
        models.Reservation.end_time > reservation.start_time
    ).first()

    if overlapping:
        return {"error": "این منبع در بازه زمانی درخواستی قبلاً رزرو شده است."}

    db_reservation = models.Reservation(**reservation.model_dump())
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return {"data": db_reservation}