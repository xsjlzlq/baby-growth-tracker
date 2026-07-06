from typing import Any, Dict, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date

from app import crud, models, schemas
from app.api import deps
from app.utils.age_calculator import calculate_age_from_birth_date

router = APIRouter()


@router.get("/growth-summary/{baby_id}")
def get_growth_summary(
    *,
    db: Session = Depends(deps.get_db),
    baby_id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Dict[str, Any]:
    """
    获取婴儿成长总结报告
    """
    # 检查婴儿是否属于当前用户
    baby = crud.baby.get(db=db, id=baby_id)
    if not baby or baby.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")

    # 获取婴儿的所有成长记录
    records = crud.growth_record.get_multi_by_baby(db=db, baby_id=baby_id)

    # 分类统计记录
    heights = []
    weights = []
    milestones = []
    diaries = []

    for record in records:
        if record.record_type == "身高":
            heights.append({
                "date": record.record_date.isoformat(),
                "value": float(record.value) if record.value else 0,
                "unit": record.unit
            })
        elif record.record_type == "体重":
            weights.append({
                "date": record.record_date.isoformat(),
                "value": float(record.value) if record.value else 0,
                "unit": record.unit
            })
        elif record.record_type == "里程碑":
            milestones.append({
                "date": record.record_date.isoformat(),
                "note": record.notes
            })
        elif record.record_type == "日记":
            diaries.append({
                "date": record.record_date.isoformat(),
                "content": record.notes
            })

    # 计算最新身高和体重
    latest_height = None
    latest_weight = None
    
    if heights:
        latest_height = sorted(heights, key=lambda x: x["date"], reverse=True)[0]
    
    if weights:
        latest_weight = sorted(weights, key=lambda x: x["date"], reverse=True)[0]

    # 计算婴儿年龄
    age_months, age_display = calculate_age_from_birth_date(baby.birth_date)

    # 统计疫苗接种情况
    vaccinations = crud.vaccination.get_multi_by_baby(db=db, baby_id=baby_id)
    total_vaccinations = len(vaccinations)
    upcoming_vaccinations = [v for v in vaccinations if v.next_due_date and v.next_due_date >= date.today()]
    
    return {
        "baby_info": {
            "id": baby.id,
            "name": baby.name,
            "gender": baby.gender,
            "birth_date": baby.birth_date.isoformat(),
            "age_months": age_months,
            "age_display": age_display
        },
        "summary": {
            "total_records": len(records),
            "height_count": len(heights),
            "weight_count": len(weights),
            "milestone_count": len(milestones),
            "diary_count": len(diaries),
            "latest_height": latest_height,
            "latest_weight": latest_weight
        },
        "vaccination_stats": {
            "total_vaccinations": total_vaccinations,
            "upcoming_count": len(upcoming_vaccinations),
            "next_due_date": min([v.next_due_date for v in upcoming_vaccinations if v.next_due_date], default=None)
        },
        "milestones": sorted(milestones, key=lambda x: x["date"], reverse=True)[:5],  # 最近5个里程碑
        "recent_diaries": sorted(diaries, key=lambda x: x["date"], reverse=True)[:5]  # 最近5篇日记
    }