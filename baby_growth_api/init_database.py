#!/usr/bin/env python3
"""Initialize database - run from project root"""

import os
import sys

project_root = os.path.dirname(os.path.abspath(__file__))

os.chdir(project_root)
os.environ['PYTHONUTF8'] = '1'
sys.path.insert(0, project_root)

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.core.database import Base
from app import crud, schemas

def create_database_if_not_exists():
    """Create database if it doesn't exist"""
    db_url = settings.SQLALCHEMY_DATABASE_URI
    
    if db_url is None:
        print("[ERROR] SQLALCHEMY_DATABASE_URI is not set")
        return False
    
    db_name = db_url.split('/')[-1]
    
    postgres_url = db_url.rsplit('/', 1)[0] + '/postgres'
    
    try:
        admin_engine = create_engine(postgres_url, isolation_level='AUTOCOMMIT')
        with admin_engine.connect() as conn:
            result = conn.execute(text(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'"))
            exists = result.fetchone() is not None
            
            if not exists:
                conn.execute(text(f"CREATE DATABASE {db_name}"))
                print(f"[OK] Created database: {db_name}")
            else:
                print(f"[OK] Database already exists: {db_name}")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to create database: {e}")
        return False

def init_db():
    print(f"Connecting to: {settings.SQLALCHEMY_DATABASE_URI}")
    
    try:
        if not create_database_if_not_exists():
            return False
        
        engine = create_engine(settings.SQLALCHEMY_DATABASE_URI)
        
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)
        print("[OK] Tables created successfully")
        
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        try:
            user = crud.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
            if not user:
                user_in = schemas.UserCreate(
                    email=settings.FIRST_SUPERUSER,
                    username="admin",
                    password=settings.FIRST_SUPERUSER_PASSWORD,
                    is_superuser=True,
                )
                user = crud.user.create(db, obj_in=user_in)
                print(f"[OK] Created super user: {user.email}")
            else:
                print(f"[OK] Super user already exists: {user.email}")
                
        finally:
            db.close()
            
        print("\n[OK] Database initialization completed!")
        return True
        
    except Exception as e:
        print(f"\n[ERROR] {e}")
        print("\nTroubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Check if database 'baby_growth' exists")
        print("3. Verify username and password in .env file")
        print("4. Check PostgreSQL logs for connection errors")
        return False

if __name__ == "__main__":
    success = init_db()
    sys.exit(0 if success else 1)
