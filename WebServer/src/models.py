"""SQLAlchemy ORM モデル定義。"""

from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    content: Mapped[str] = mapped_column(String(500), nullable=False)
    user: Mapped[str] = mapped_column(String(100), nullable=False, default="default")
    amount: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    # 論理削除用。NULL の場合は未削除、日時が入っていれば削除済みとみなす
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)
