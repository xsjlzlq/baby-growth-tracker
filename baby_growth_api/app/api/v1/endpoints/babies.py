from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.Baby])
def read_babies(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve babies.
    """
    babies = crud.baby.get_multi_by_owner(
        db=db, owner_id=current_user.id, skip=skip, limit=limit
    )
    return babies

@router.post("/", response_model=schemas.Baby)
def create_baby(
    *,
    db: Session = Depends(deps.get_db),
    baby_in: schemas.BabyCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new baby.
    """
    baby = crud.baby.create_with_owner(db=db, obj_in=baby_in, owner_id=current_user.id)
    return baby

@router.put("/{id}", response_model=schemas.Baby)
def update_baby(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    baby_in: schemas.BabyUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a baby.
    """
    baby = crud.baby.get(db=db, id=id)
    if not baby:
        raise HTTPException(status_code=404, detail="Baby not found")
    if baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    baby = crud.baby.update(db=db, db_obj=baby, obj_in=baby_in)
    return baby

@router.get("/{id}", response_model=schemas.Baby)
def read_baby(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get baby by ID.
    """
    baby = crud.baby.get(db=db, id=id)
    if not baby:
        raise HTTPException(status_code=404, detail="Baby not found")
    if baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    return baby

@router.delete("/{id}", response_model=schemas.Baby)
def delete_baby(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a baby.
    """
    baby = crud.baby.get(db=db, id=id)
    if not baby:
        raise HTTPException(status_code=404, detail="Baby not found")
    if baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    baby = crud.baby.remove(db=db, id=id)
    return baby