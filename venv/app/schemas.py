from pydantic import BaseModel, Field
from datetime import datetime

class ResourceCreate(BaseModel):
    name: str = Field(..., example="اتاق کنفرانس الف")
    description: str | None = None

class ResourceOut(ResourceCreate):
    id: int

    class Config:
        from_attributes = True

class ReservationCreate(BaseModel):
    resource_id: int
    user_name: str = Field(..., example="علی رضایی")
    start_time: datetime
    end_time: datetime

class ReservationOut(ReservationCreate):
    id: int

    class Config:
        from_attributes = True