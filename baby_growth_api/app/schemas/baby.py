from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator
from app.utils.age_calculator import calculate_age_from_birth_date


class BabyBase(BaseModel):
    name: str
    birth_date: date
    gender: str
    id_number: Optional[str] = None
    father_name: Optional[str] = None
    mother_name: Optional[str] = None
    avatar: Optional[str] = None
    blood_type: Optional[str] = None
    birth_height: Optional[int] = None
    birth_weight: Optional[int] = None
    allergy_info: Optional[str] = None
    notes: Optional[str] = None


class BabyCreate(BabyBase):
    pass


class BabyUpdate(BaseModel):
    name: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    id_number: Optional[str] = None
    father_name: Optional[str] = None
    mother_name: Optional[str] = None
    avatar: Optional[str] = None
    blood_type: Optional[str] = None
    birth_height: Optional[int] = None
    birth_weight: Optional[int] = None
    allergy_info: Optional[str] = None
    notes: Optional[str] = None


class BabyInDBBase(BabyBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    @field_validator('created_at', 'updated_at', 'birth_date', mode='before')
    @classmethod
    def parse_dates(cls, v):
        if v is None:
            return v
        return v


class Baby(BabyInDBBase):
    age_months: int = 0
    age_display: str = ""
    
    model_config = ConfigDict(from_attributes=True)
    
    @field_validator('birth_date', mode='before')
    @classmethod
    def validate_birth_date(cls, v):
        if hasattr(v, 'year'):
            return date(v.year, v.month, v.day)
        return v
    
    @field_validator('created_at', 'updated_at', mode='before')
    @classmethod
    def parse_datetime_fields(cls, v):
        if v is None:
            return v
        if hasattr(v, 'year'):
            return datetime(v.year, v.month, v.day, v.hour, v.minute, v.second, v.microsecond, tzinfo=v.tzinfo if hasattr(v, 'tzinfo') else None)
        return v
    
    @classmethod
    def from_orm(cls, obj):
        age_months, age_display = calculate_age_from_birth_date(obj.birth_date)
        data = {
            **obj.__dict__,
            'age_months': age_months,
            'age_display': age_display
        }
        return cls(**data)


class BabyInDB(BabyInDBBase):
    pass