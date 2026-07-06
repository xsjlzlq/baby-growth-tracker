from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.baby_photo import BabyPhoto
from app.schemas.baby_photo import PhotoCreate, PhotoUpdate

class CRUDPhoto(CRUDBase[BabyPhoto, PhotoCreate, PhotoUpdate]):
    def get_multi_by_baby(
        self, db: Session, *, baby_id: int, skip: int = 0, limit: int = 100
    ) -> list[BabyPhoto]:
        return (
            db.query(self.model)
            .filter(BabyPhoto.baby_id == baby_id)
            .order_by(BabyPhoto.photo_date.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(
        self, db: Session, *, obj_in: PhotoCreate
    ) -> BabyPhoto:
        obj_in_data = obj_in.model_dump()
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

photo = CRUDPhoto(BabyPhoto)
