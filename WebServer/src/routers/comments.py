"""コメントの閲覧・投稿・削除API。"""

from datetime import datetime, timezone
import logging

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Comment
from ..schemas import CommentCreate, CommentOut

router = APIRouter(prefix="/comments", tags=["comments"])


@router.get("", response_model=list[CommentOut])
def list_comments(
    live: int | None = Query(default=None, description="絞り込むライブのID"),
    db: Session = Depends(get_db),
) -> list[Comment]:
    """コメント一覧を返す。liveを指定した場合はそのライブのコメントに絞り込む。"""
    stmt = select(Comment).where(Comment.deleted_at.is_(None))
    logging.info(f"list_comments: live={live}")
    if live is not None:
        stmt = stmt.where(Comment.live == live)
    stmt = stmt.order_by(Comment.id.asc())
    return list(db.execute(stmt).scalars().all())


@router.post("", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def create_comment(payload: CommentCreate, db: Session = Depends(get_db)) -> Comment:
    """新しいコメントを投稿する。"""
    comment = Comment(
        content=payload.content,
        user=payload.user,
        amount=payload.amount,
        live=payload.live,
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(comment_id: int, db: Session = Depends(get_db)) -> None:
    """指定したIDのコメントを論理削除する（deleted_at に削除日時を設定する）。"""
    comment = db.get(Comment, comment_id)
    if comment is None or comment.deleted_at is not None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")

    comment.deleted_at = datetime.now(timezone.utc)
    db.commit()
