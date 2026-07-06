from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.baby import Baby
from app.schemas.baby import BabyCreate, BabyUpdate

class CRUDBaby(CRUDBase[Baby, BabyCreate, BabyUpdate]):
    def get_multi_by_owner(
        self, db: Session, *, owner_id: int, skip: int = 0, limit: int = 100
    ) -> list[Baby]:
        return (
            db.query(self.model)
            .filter(Baby.user_id == owner_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def create_with_owner(
        self, db: Session, *, obj_in: BabyCreate, owner_id: int
    ) -> Baby:
        obj_in_data = obj_in.model_dump()
        obj_in_data["user_id"] = owner_id
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

baby = CRUDBaby(Baby)