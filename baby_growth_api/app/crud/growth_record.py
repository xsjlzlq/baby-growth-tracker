from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.growth_record import GrowthRecord
from app.schemas.growth_record import GrowthRecordCreate, GrowthRecordUpdate

class CRUDGrowthRecord(CRUDBase[GrowthRecord, GrowthRecordCreate, GrowthRecordUpdate]):
    def get_multi_by_baby(
        self, db: Session, *, baby_id: int, skip: int = 0, limit: int = 100
    ) -> list[GrowthRecord]:
        return (
            db.query(self.model)
            .filter(GrowthRecord.baby_id == baby_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_with_baby(
        self, db: Session, *, obj_in: GrowthRecordCreate, baby_id: int
    ) -> GrowthRecord:
        obj_in_data = obj_in.model_dump()
        obj_in_data["baby_id"] = baby_id
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

growth_record = CRUDGrowthRecord(GrowthRecord)