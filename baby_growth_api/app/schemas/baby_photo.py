from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator


class PhotoBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    file_path: str
    photo_date: date

    @field_validator('photo_date', mode='before')
    @classmethod
    def parse_photo_date(cls, v):
        if isinstance(v, str):
            return date.fromisoformat(v)
        return v


class PhotoCreate(PhotoBase):
    baby_id: int


class PhotoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    photo_date: Optional[date] = None


class PhotoInDBBase(PhotoBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    baby_id: int
    created_at: datetime
    updated_at: datetime


class Photo(PhotoInDBBase):
    pass


class PhotoInDB(PhotoInDBBase):
    pass
