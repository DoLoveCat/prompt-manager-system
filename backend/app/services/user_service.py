# backend/app/services/user_service.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate
import uuid


#创建用户
async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    new_user = User(
        id=uuid.uuid4(),
        username=user_in.username,
        email=user_in.email,
        api_key="temp_key"  # TODO: 后续加入API Key生成逻辑
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

#查找用户（by email）
async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()