from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers.tasks import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mini Tasks API"
)

app.include_router(router)