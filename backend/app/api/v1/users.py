from fastapi import APIRouter, HTTPException
from app.schemas.user import UserCreate, UserRead
from uuid import uuid4
from datetime import datetime

router = APIRouter()

# 模拟数据库
fake_users_db = {}

@router.post("/register", response_model=UserRead)
async def register(user: UserCreate):
    if user.email in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = {
        "id": uuid4(),
        "username": user.username,
        "email": user.email,
        "created_at": datetime.utcnow()
    }
    fake_users_db[user.email] = new_user
    return new_user


@router.post("/login")
async def login(data: dict):
    email = data.get("email")
    if email not in fake_users_db:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "access_token": "fake.jwt.token",  # 假的 token，之后你可以接上 JWT 逻辑
        "token_type": "bearer"
    }
