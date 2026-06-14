from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Advanced Reservation System API")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/resources/", response_model=schemas.ResourceOut, status_code=status.HTTP_201_CREATED)
def create_resource(resource: schemas.ResourceCreate, db: Session = Depends(get_db)):
    """ایجاد یک منبع جدید (مثلاً یک میز یا اتاق)"""
    return crud.create_resource(db=db, resource=resource)

@app.post("/reservations/", response_model=schemas.ReservationOut, status_code=status.HTTP_201_CREATED)
def create_reservation(reservation: schemas.ReservationCreate, db: Session = Depends(get_db)):
    """ثبت رزرو جدید با بررسی عدم تداخل زمانی"""
    result = crud.create_reservation(db=db, reservation=reservation)
    
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
        
    return result["data"]