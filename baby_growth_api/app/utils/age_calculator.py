from datetime import date
from typing import Tuple


def calculate_age_from_birth_date(birth_date: date) -> Tuple[int, str]:
    """
    根据出生日期计算婴儿年龄
    返回年龄（月）和描述文本
    """
    today = date.today()
    months = (today.year - birth_date.year) * 12 + (today.month - birth_date.month)
    
    # 如果本月的日期小于出生日期，则减去一个月
    if today.day < birth_date.day:
        months -= 1
    
    if months < 12:
        age_unit = f"{months}个月"
    else:
        years = months // 12
        remaining_months = months % 12
        if remaining_months > 0:
            age_unit = f"{years}岁{remaining_months}个月"
        else:
            age_unit = f"{years}岁"
    
    return months, age_unit