# backend/app/core/security.py
from jose import JWTError, jwt
from datetime import datetime, timedelta
from app.core.config import get_settings


from fastapi import Header, HTTPException
# API


settings = get_settings()

ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int = 60):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        return None



#API Key 验证（用于用户隔离）
async def verify_api_key(x_api_key: str = Header(...)):
    # 示例：用数据库查验Key是否有效
    if x_api_key != "your-hardcoded-test-key":  # TODO: 替换成数据库查验
        raise HTTPException(status_code=403, detail="Invalid API Key")
