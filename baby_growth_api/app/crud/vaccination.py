from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.vaccination import Vaccination
from app.schemas.vaccination import VaccinationCreate, VaccinationUpdate

class CRDVaccination(CRUDBase[Vaccination, VaccinationCreate, VaccinationUpdate]):
    def get_multi_by_baby(
        self, db: Session, *, baby_id: int, skip: int = 0, limit: int = 100
    ) -> list[Vaccination]:
        return (
            db.query(self.model)
            .filter(Vaccination.baby_id == baby_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_with_baby(
        self, db: Session, *, obj_in: VaccinationCreate, baby_id: int
    ) -> Vaccination:
        obj_in_data = obj_in.model_dump()
        obj_in_data["baby_id"] = baby_id
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

vaccination = CRDVaccination(Vaccination)