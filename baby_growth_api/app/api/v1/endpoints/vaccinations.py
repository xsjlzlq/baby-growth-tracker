from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.Vaccination])
def read_vaccinations(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve vaccination records.
    """
    # 获取用户所有的婴儿
    babies = crud.baby.get_multi_by_owner(db=db, owner_id=current_user.id)
    baby_ids = [baby.id for baby in babies]
    
    # 根据婴儿ID列表获取疫苗记录
    vaccinations = []
    for baby_id in baby_ids:
        baby_vaccinations = crud.vaccination.get_multi_by_baby(db=db, baby_id=baby_id, skip=skip, limit=limit)
        vaccinations.extend(baby_vaccinations)
    return vaccinations

@router.post("/", response_model=schemas.Vaccination)
def create_vaccination(
    *,
    db: Session = Depends(deps.get_db),
    vaccination_in: schemas.VaccinationCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new vaccination record.
    """
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=vaccination_in.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    vaccination = crud.vaccination.create_with_baby(db=db, obj_in=vaccination_in, baby_id=vaccination_in.baby_id)
    return vaccination

@router.put("/{id}", response_model=schemas.Vaccination)
def update_vaccination(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    vaccination_in: schemas.VaccinationUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a vaccination record.
    """
    vaccination = crud.vaccination.get(db=db, id=id)
    if not vaccination:
        raise HTTPException(status_code=404, detail="Vaccination record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=vaccination.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    vaccination = crud.vaccination.update(db=db, db_obj=vaccination, obj_in=vaccination_in)
    return vaccination

@router.get("/{id}", response_model=schemas.Vaccination)
def read_vaccination(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get vaccination record by ID.
    """
    vaccination = crud.vaccination.get(db=db, id=id)
    if not vaccination:
        raise HTTPException(status_code=404, detail="Vaccination record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=vaccination.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    return vaccination

@router.delete("/{id}", response_model=schemas.Vaccination)
def delete_vaccination(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a vaccination record.
    """
    vaccination = crud.vaccination.get(db=db, id=id)
    if not vaccination:
        raise HTTPException(status_code=404, detail="Vaccination record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=vaccination.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    vaccination = crud.vaccination.remove(db=db, id=id)
    return vaccination