# backend/app/services/prompt_service.py
from app.models.prompt import Prompt
from app.schemas.prompt import PromptCreate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid
from datetime import datetime

#创建提示词
async def create_prompt(db: AsyncSession, user_id: uuid.UUID, prompt_in: PromptCreate) -> Prompt:
    new_prompt = Prompt(
        id=uuid.uuid4(),
        user_id=user_id,
        title=prompt_in.title,
        content=prompt_in.content,
        description=prompt_in.description,
        tags=prompt_in.tags,
        category=prompt_in.category,
        variables=prompt_in.variables,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(new_prompt)
    await db.commit()
    await db.refresh(new_prompt)
    return new_prompt


#查询提示词列表（按用户）
async def list_prompts(db: AsyncSession, user_id: uuid.UUID) -> list[Prompt]:
    result = await db.execute(select(Prompt).where(Prompt.user_id == user_id))
    return result.scalars().all()

#查询单个提示词
async def get_prompt_by_id(db: AsyncSession, prompt_id: uuid.UUID) -> Prompt | None:
    result = await db.execute(select(Prompt).where(Prompt.id == prompt_id))
    return result.scalar_one_or_none()

