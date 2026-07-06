from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class VaccinationBase(BaseModel):
    vaccine_name: str
    vaccine_date: date
    next_due_date: Optional[date] = None
    notes: Optional[str] = None

class VaccinationCreate(VaccinationBase):
    baby_id: int

class VaccinationUpdate(VaccinationBase):
    vaccine_name: Optional[str] = None
    vaccine_date: Optional[date] = None
    next_due_date: Optional[date] = None
    notes: Optional[str] = None

class VaccinationInDBBase(VaccinationBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    baby_id: int
    created_at: datetime
    updated_at: datetime

class Vaccination(VaccinationInDBBase):
    pass

class VaccinationInDB(VaccinationInDBBase):
    pass