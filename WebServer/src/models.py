"""SQLAlchemy ORM モデル定義。"""

from datetime import datetime, timezone
from enum import Enum

from sqlalchemy import DateTime, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class CounterKind(str, Enum):
    """Counterテーブルで管理する数字の種類。"""

    LIKE = "like"
    SUBSCRIBER = "subscriber"


class Counter(Base):
    """配信ごとの各種カウント（いいね数・登録者数など）をまとめて管理するテーブル。"""

    __tablename__ = "counters"
    __table_args__ = (UniqueConstraint("live", "kind", name="uq_counters_live_kind"),)

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # どの配信のカウントかを表す
    live: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    # カウントの種類（CounterKindの値）。1配信につき種類ごとに1行で集計する
    kind: Mapped[str] = mapped_column(String(50), nullable=False)
    count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    content: Mapped[str] = mapped_column(String(500), nullable=False)
    user: Mapped[str] = mapped_column(String(100), nullable=False, default="default")
    amount: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    # どの配信に対するコメントかを表す。頻繁にWHERE条件に使われるためindexを付与する
    live: Mapped[int] = mapped_column(Integer, nullable=False, default=1, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    # 論理削除用。NULL の場合は未削除、日時が入っていれば削除済みとみなす
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)
