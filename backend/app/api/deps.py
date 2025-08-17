# backend/app/api/deps.py
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
#数据库连接依赖


from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.core.security import verify_token
from app.models.user import User
from app.services.user_service import get_user_by_email
from sqlalchemy.ext.asyncio import AsyncSession

#解出当前用户
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/users/login")


#get_db：数据库连接依赖
async def get_db_session() -> AsyncSession:
    async for session in get_db():
        yield session



#get_current_user：通过 JWT 解出当前用户
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db_session)
) -> User:
    email = verify_token(token)
    if not email:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = await get_user_by_email(db, email=email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user



from fastapi import Header

async def verify_api_key(x_api_key: str = Header(...)):
    from app.core.config import settings
    if x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API Key",
        )