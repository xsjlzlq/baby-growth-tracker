from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.api import deps
import os
import uuid
from datetime import date

router = APIRouter()

UPLOAD_DIR = "uploads/photos"

@router.get("/", response_model=List[schemas.Photo])
def read_photos(
    baby_id: int,
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    baby = crud.baby.get(db=db, id=baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Baby not found")
    photos = crud.photo.get_multi_by_baby(db=db, baby_id=baby_id, skip=skip, limit=limit)
    return photos

@router.post("/", response_model=schemas.Photo)
def create_photo(
    baby_id: int = Form(...),
    title: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    photo_date: Optional[date] = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    baby = crud.baby.get(db=db, id=baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_ext = "jpg"
    if file.filename and "." in file.filename:
        file_ext = file.filename.split(".")[-1]
    unique_filename = f"{baby_id}_{uuid.uuid4().hex[:8]}.{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    content = file.file.read()
    with open(file_path, "wb") as f:
        f.write(content)
    
    photo_in = schemas.PhotoCreate(
        baby_id=baby_id,
        title=title,
        description=description,
        photo_date=photo_date or date.today(),
        file_path=file_path
    )
    photo = crud.photo.create(db=db, obj_in=photo_in)
    return photo

@router.delete("/{id}", response_model=schemas.Photo)
def delete_photo(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    photo = crud.photo.get(db=db, id=id)
    if not photo:
        raise HTTPException(status_code=404, detail="Photo not found")
    
    baby = crud.baby.get(db=db, id=photo.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    file_path = photo.file_path
    if file_path and os.path.exists(file_path):
        os.remove(file_path)
    
    photo = crud.photo.remove(db=db, id=id)
    return photo
