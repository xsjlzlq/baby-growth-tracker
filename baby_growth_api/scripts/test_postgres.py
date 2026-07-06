#!/usr/bin/env python3
"""Test PostgreSQL connection for baby growth API"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from app.core.config import settings

def test_postgresql_connection():
    """Test connection to PostgreSQL database"""
    print(f"Testing connection to: {settings.SQLALCHEMY_DATABASE_URI}")
    
    try:
        # Create engine
        engine = create_engine(settings.SQLALCHEMY_DATABASE_URI)
        
        # Test connection
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("[OK] Successfully connected to PostgreSQL!")
            print(f"   Database URL: {settings.SQLALCHEMY_DATABASE_URI}")
            return True
            
    except OperationalError as e:
        print("[ERROR] Failed to connect to PostgreSQL")
        print(f"   Error: {e}")
        print("\nPlease make sure:")
        print("1. PostgreSQL is installed and running")
        print("2. Database 'baby_growth' exists")
        print("3. User 'postgres' with password 'postgres' has access")
        print("\nTo create the database, run:")
        print("   createdb -U postgres baby_growth")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = test_postgresql_connection()
    sys.exit(0 if success else 1)
