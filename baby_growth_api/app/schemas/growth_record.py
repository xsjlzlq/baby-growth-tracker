from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class GrowthRecordBase(BaseModel):
    record_type: str  # 身高/体重/疫苗/里程碑/日记
    value: Optional[str] = None
    unit: Optional[str] = None
    record_date: date
    notes: Optional[str] = None
    photo_path: Optional[str] = None

class GrowthRecordCreate(GrowthRecordBase):
    baby_id: int

class GrowthRecordUpdate(GrowthRecordBase):
    record_type: Optional[str] = None
    value: Optional[str] = None
    unit: Optional[str] = None
    record_date: Optional[date] = None
    notes: Optional[str] = None
    photo_path: Optional[str] = None

class GrowthRecordInDBBase(GrowthRecordBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    baby_id: int
    created_at: datetime
    updated_at: datetime

class GrowthRecord(GrowthRecordInDBBase):
    pass

class GrowthRecordInDB(GrowthRecordInDBBase):
    pass