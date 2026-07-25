from fastapi import FastAPI

from src.database import Base, engine
from src.routers.comments import router as comments_router

# アプリ起動時にテーブルが無ければ作成する
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(comments_router)


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}