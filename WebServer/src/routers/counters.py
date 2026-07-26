"""配信ごとの各種カウント（いいね数・登録者数）を管理するAPI。"""

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Counter, CounterKind
from ..schemas import LikeOut, SubscriberOut

router = APIRouter(tags=["counters"])


def _get_count(db: Session, live: int, kind: CounterKind) -> int:
    """指定した配信・種類の現在のカウントを返す。まだ無い場合は0を返す。"""
    counter = db.execute(
        select(Counter).where(Counter.live == live, Counter.kind == kind.value)
    ).scalar_one_or_none()
    return counter.count if counter is not None else 0


def _increment_count(db: Session, live: int, kind: CounterKind) -> int:
    """指定した配信・種類のカウントを1つ加算し、加算後の値を返す。"""
    # 同時アクセスでのカウントずれを防ぐため、行ロックを取得してから更新する
    counter = db.execute(
        select(Counter).where(Counter.live == live, Counter.kind == kind.value).with_for_update()
    ).scalar_one_or_none()
    if counter is None:
        counter = Counter(live=live, kind=kind.value, count=0)
        db.add(counter)
        db.flush()

    counter.count += 1
    db.commit()
    db.refresh(counter)
    return counter.count


@router.get("/likes/{live}", response_model=LikeOut)
def get_like_count(live: int, db: Session = Depends(get_db)) -> LikeOut:
    """指定した配信の現在のいいね数を返す。"""
    return LikeOut(live=live, count=_get_count(db, live, CounterKind.LIKE))


@router.post("/likes/{live}", response_model=LikeOut)
def add_like(live: int, db: Session = Depends(get_db)) -> LikeOut:
    """指定した配信にいいねを1つ追加し、加算後のいいね数を返す。"""
    return LikeOut(live=live, count=_increment_count(db, live, CounterKind.LIKE))


@router.get("/subscribers/{live}", response_model=SubscriberOut)
def get_subscriber_count(live: int, db: Session = Depends(get_db)) -> SubscriberOut:
    """指定した配信の現在の登録者数を返す。"""
    return SubscriberOut(live=live, count=_get_count(db, live, CounterKind.SUBSCRIBER))


@router.post("/subscribers/{live}", response_model=SubscriberOut)
def add_subscriber(live: int, db: Session = Depends(get_db)) -> SubscriberOut:
    """指定した配信の登録者数を1つ加算し、加算後の登録者数を返す。"""
    return SubscriberOut(live=live, count=_increment_count(db, live, CounterKind.SUBSCRIBER))
