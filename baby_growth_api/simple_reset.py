#!/usr/bin/env python3
"""
宝宝成长记录系统 - 简化数据库重置脚本
"""
import sys
import os
from datetime import datetime, date
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import Base
from app.models.user import User
from app.models.baby import Baby
from app.models.growth_record import GrowthRecord
from app.models.vaccination import Vaccination

def simple_hash_password(password):
    """简单的密码哈希函数"""
    import hashlib
    import hmac
    secret_key = "baby_growth_system_secret_key"
    return hmac.new(secret_key.encode(), password.encode(), hashlib.sha256).hexdigest()

def verify_simple_password(password, hashed_password):
    """简单的密码验证函数"""
    return simple_hash_password(password) == hashed_password

def init_database():
    """初始化数据库并创建测试数据"""
    
    # 创建数据库引擎
    engine = create_engine(
        "sqlite:///./baby_growth.db",
        connect_args={"check_same_thread": False}
    )
    
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    
    # 创建会话
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        print("🗄️ 开始创建测试数据...")
        
        # 创建测试用户
        test_users = [
            {
                "username": "test",
                "email": "test@example.com",
                "password": "123",
                "is_active": True,
                "is_superuser": False
            },
            {
                "username": "admin",
                "email": "admin@example.com", 
                "password": "admin",
                "is_active": True,
                "is_superuser": True
            },
            {
                "username": "demo",
                "email": "demo@example.com",
                "password": "demo",
                "is_active": True,
                "is_superuser": False
            }
        ]
        
        created_users = []
        for user_data in test_users:
            # 检查用户是否已存在
            existing_user = db.query(User).filter(
                (User.username == user_data["username"]) | 
                (User.email == user_data["email"])
            ).first()
            
            if not existing_user:
                user = User(
                    username=user_data["username"],
                    email=user_data["email"],
                    hashed_password=simple_hash_password(user_data["password"]),
                    is_active=user_data["is_active"],
                    is_superuser=user_data["is_superuser"],
                    created_at=datetime.utcnow()
                )
                db.add(user)
                db.commit()
                db.refresh(user)
                created_users.append(user)
                print(f"✅ 创建用户: {user.username} ({user.email})")
            else:
                created_users.append(existing_user)
                print(f"ℹ️  用户已存在: {existing_user.username} ({existing_user.email})")
        
        # 为第一个用户创建测试宝宝数据
        if created_users:
            test_user = created_users[0]
            
            # 检查是否已有宝宝数据
            existing_babies = db.query(Baby).filter(Baby.user_id == test_user.id).all()
            
            if not existing_babies:
                # 创建测试宝宝
                test_babies = [
                    {
                        "name": "小明",
                        "birth_date": date(2023, 1, 15),
                        "gender": "男",
                        "avatar": None
                    },
                    {
                        "name": "小红",
                        "birth_date": date(2024, 3, 20),
                        "gender": "女", 
                        "avatar": None
                    }
                ]
                
                created_babies = []
                for baby_data in test_babies:
                    baby = Baby(
                        name=baby_data["name"],
                        birth_date=baby_data["birth_date"],
                        gender=baby_data["gender"],
                        avatar=baby_data["avatar"],
                        user_id=test_user.id,
                        created_at=datetime.utcnow(),
                        updated_at=datetime.utcnow()
                    )
                    db.add(baby)
                    db.commit()
                    db.refresh(baby)
                    created_babies.append(baby)
                    print(f"✅ 创建宝宝: {baby.name} ({baby.gender})")
                
                # 为第一个宝宝创建成长记录
                if created_babies:
                    baby = created_babies[0]
                    
                    growth_records = [
                        {
                            "record_type": "身高",
                            "value": "75",
                            "unit": "cm",
                            "record_date": date(2024, 6, 1),
                            "notes": "6个月体检记录"
                        },
                        {
                            "record_type": "体重", 
                            "value": "8.5",
                            "unit": "kg",
                            "record_date": date(2024, 6, 1),
                            "notes": "6个月体检记录"
                        },
                        {
                            "record_type": "里程碑",
                            "value": "会坐",
                            "unit": "",
                            "record_date": date(2024, 5, 15),
                            "notes": "小明第一次独立坐稳"
                        }
                    ]
                    
                    for record_data in growth_records:
                        record = GrowthRecord(
                            baby_id=baby.id,
                            record_type=record_data["record_type"],
                            value=record_data["value"],
                            unit=record_data["unit"],
                            record_date=record_data["record_date"],
                            notes=record_data["notes"],
                            created_at=datetime.utcnow(),
                            updated_at=datetime.utcnow()
                        )
                        db.add(record)
                        db.commit()
                        print(f"✅ 创建成长记录: {record.record_type} - {record.value} {record.unit}")
                    
                    # 创建疫苗记录
                    vaccination_records = [
                        {
                            "vaccine_name": "五联疫苗",
                            "vaccine_date": date(2024, 1, 15),
                            "next_due_date": date(2024, 2, 15),
                            "notes": "第一针五联疫苗"
                        },
                        {
                            "vaccine_name": "麻风疫苗",
                            "vaccine_date": date(2024, 3, 15),
                            "next_due_date": None,
                            "notes": "8个月麻风疫苗"
                        }
                    ]
                    
                    for vac_data in vaccination_records:
                        vaccination = Vaccination(
                            baby_id=baby.id,
                            vaccine_name=vac_data["vaccine_name"],
                            vaccine_date=vac_data["vaccine_date"],
                            next_due_date=vac_data["next_due_date"],
                            notes=vac_data["notes"],
                            created_at=datetime.utcnow(),
                            updated_at=datetime.utcnow()
                        )
                        db.add(vaccination)
                        db.commit()
                        print(f"✅ 创建疫苗记录: {vaccination.vaccine_name}")
        
        print("\n🎉 数据库初始化完成!")
        print(f"📁 数据库文件: baby_growth.db")
        
        # 显示登录信息
        print("\n🔐 登录信息:")
        print("   用户名: test")
        print("   密码: 123")
        print("\n   管理员:")
        print("   用户名: admin")
        print("   密码: admin")
        
    except Exception as e:
        print(f"❌ 数据库初始化失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        db.close()
    
    return True

if __name__ == "__main__":
    print("🚀 正在初始化宝宝成长记录系统数据库...")
    print("=" * 50)
    
    success = init_database()
    
    if success:
        print("\n" + "=" * 50)
        print("🎊 初始化完成!")
        print("📱 API文档地址: http://localhost:8003/docs")
        print("🔧 API调试地址: http://localhost:8003/redoc")
        print("\n🚀 启动命令: python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8003")
    else:
        print("❌ 初始化失败，请检查错误信息")
        sys.exit(1)