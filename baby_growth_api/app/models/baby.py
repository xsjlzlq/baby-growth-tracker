from sqlalchemy import Boolean, Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Baby(Base):
    __tablename__ = "babies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    birth_date = Column(Date, nullable=False)
    gender = Column(String, nullable=False)
    id_number = Column(String, nullable=True)
    father_name = Column(String, nullable=True)
    mother_name = Column(String, nullable=True)
    avatar = Column(String, nullable=True)
    blood_type = Column(String(10), nullable=True)
    birth_height = Column(Integer, nullable=True)
    birth_weight = Column(Integer, nullable=True)
    allergy_info = Column(String(500), nullable=True)
    notes = Column(String(1000), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="babies")
    growth_records = relationship("GrowthRecord", back_populates="baby")
    vaccinations = relationship("Vaccination", back_populates="baby")
    photos = relationship("BabyPhoto", back_populates="baby")