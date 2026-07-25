"""リクエスト/レスポンス用のPydanticスキーマ。"""

from datetime import datetime

from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    content: str = Field(min_length=1, max_length=500)
    user: str = Field(default="default", max_length=100)
    amount: int = Field(default=0)


class CommentOut(BaseModel):
    id: int
    content: str
    user: str
    amount: int
    created_at: datetime

    model_config = {"from_attributes": True}
