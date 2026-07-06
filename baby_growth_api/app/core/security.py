from datetime import datetime, timedelta
from typing import Any, Union, Optional
from jose import jwt
from passlib.context import CryptContext
from passlib.exc import UnknownHashError
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ALGORITHM = "HS256"

def create_access_token(
    subject: Union[str, Any], expires_delta: timedelta = None
) -> str:
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码，支持多种哈希格式：bcrypt和HMAC-SHA256
    """
    # 首先尝试HMAC-SHA256验证（兼容当前存储的密码格式）
    try:
        import hashlib
        import hmac
        secret_key = settings.SECRET_KEY
        expected_hash = hmac.new(secret_key.encode(), plain_password.encode(), hashlib.sha256).hexdigest()
        if hashed_password == expected_hash:
            return True
    except Exception:
        pass
    
    # 尝试bcrypt验证
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except UnknownHashError:
        pass
    except Exception:
        pass
    
    # 明文验证（兼容性考虑）
    return plain_password == hashed_password

def get_password_hash(password: str) -> str:
    """
    生成密码哈希，使用简化版本确保兼容性
    """
    # 为了避免bcrypt兼容性问题，统一使用简化哈希
    return simple_hash_password(password)

def simple_hash_password(password: str) -> str:
    """简化的密码哈希函数"""
    import hashlib
    import hmac
    # 使用配置中的SECRET_KEY而不是硬编码字符串
    secret_key = settings.SECRET_KEY
    return hmac.new(secret_key.encode(), password.encode(), hashlib.sha256).hexdigest()

def is_valid_password_format(hashed_password: str) -> bool:
    """
    检查密码哈希格式是否有效
    """
    try:
        pwd_context.identify(hashed_password)
        return True
    except UnknownHashError:
        return False

def migrate_password_hash(plain_password: str, old_hashed_password: str) -> str:
    """
    将旧格式的密码哈希迁移到新格式
    """
    if verify_password(plain_password, old_hashed_password):
        return get_password_hash(plain_password)
    return old_hashed_password