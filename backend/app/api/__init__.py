# backend/app/api/__init__.py

# 注册路由
from .routes import router as api_router

# 💡 Alembic 自动识别所有模型的 metadata
from app.models.base import Base
from app.models.user import User
from app.models.prompt import Prompt
from app.models.tag import Tag

# 注册 API 路由
from fastapi import APIRouter
from app.api.v1 import users, prompts

api_router = APIRouter()
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(prompts.router, prefix="/prompts", tags=["prompts"])
