from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.GrowthRecord])
def read_records(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve growth records.
    """
    records = (
        db.query(models.GrowthRecord)
        .join(models.Baby)
        .filter(models.Baby.user_id == current_user.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    return records

@router.post("/", response_model=schemas.GrowthRecord)
def create_record(
    *,
    db: Session = Depends(deps.get_db),
    record_in: schemas.GrowthRecordCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new growth record.
    """
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=record_in.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    record = crud.growth_record.create_with_baby(db=db, obj_in=record_in, baby_id=record_in.baby_id)
    return record

@router.put("/{id}", response_model=schemas.GrowthRecord)
def update_record(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    record_in: schemas.GrowthRecordUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a growth record.
    """
    record = crud.growth_record.get(db=db, id=id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=record.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    record = crud.growth_record.update(db=db, db_obj=record, obj_in=record_in)
    return record

@router.get("/{id}", response_model=schemas.GrowthRecord)
def read_record(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get growth record by ID.
    """
    record = crud.growth_record.get(db=db, id=id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=record.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    return record

@router.delete("/{id}", response_model=schemas.GrowthRecord)
def delete_record(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a growth record.
    """
    record = crud.growth_record.get(db=db, id=id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=record.baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    record = crud.growth_record.remove(db=db, id=id)
    return record

@router.get("/chart/{baby_id}")
def read_chart_data(
    *,
    db: Session = Depends(deps.get_db),
    baby_id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get chart data for baby growth.
    """
    # Check if baby belongs to user
    baby = crud.baby.get(db=db, id=baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    records = crud.growth_record.get_multi_by_baby(db=db, baby_id=baby_id)
    
    # Process data for charts
    height_data = []
    weight_data = []
    
    for record in records:
        if record.record_type == "身高":
            height_data.append({
                "date": record.record_date.isoformat(),
                "value": float(record.value) if record.value else 0,
                "unit": record.unit
            })
        elif record.record_type == "体重":
            weight_data.append({
                "date": record.record_date.isoformat(),
                "value": float(record.value) if record.value else 0,
                "unit": record.unit
            })
    
    return {
        "height": sorted(height_data, key=lambda x: x["date"]),
        "weight": sorted(weight_data, key=lambda x: x["date"])
    }