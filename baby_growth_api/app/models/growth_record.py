from sqlalchemy import Boolean, Column, Integer, String, Text, Date, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class GrowthRecord(Base):
    __tablename__ = "growth_records"

    id = Column(Integer, primary_key=True, index=True)
    baby_id = Column(Integer, ForeignKey("babies.id"), nullable=False)
    record_type = Column(String, nullable=False)  # 身高/体重/疫苗/里程碑/日记
    value = Column(String, nullable=True)
    unit = Column(String, nullable=True)
    record_date = Column(Date, nullable=False)
    notes = Column(Text, nullable=True)
    photo_path = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    baby = relationship("Baby", back_populates="growth_records")