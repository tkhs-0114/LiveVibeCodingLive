"""MySQL (SQLAlchemy) の接続設定。"""

import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

# リポジトリルートの .env を読み込む（database.py: WebServer/src/database.py -> parents[2] がリポジトリルート）
# docker composeで起動する場合は環境変数が直接注入されるため、.envが存在しなくても問題ない
REPO_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(REPO_ROOT / ".env")

MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "livevibe")
MYSQL_USER = os.getenv("MYSQL_USER", "livevibe")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")

DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}?charset=utf8mb4"
)

engine = create_engine(
    DATABASE_URL,
    # 接続断を検知して自動的に再接続する
    pool_pre_ping=True,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db() -> Session:
    """リクエストごとのDBセッションを提供するFastAPI依存関数。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
