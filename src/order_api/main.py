from fastapi import FastAPI
from order_api.db import Base, engine
from contextlib import asynccontextmanager
from order_api.routers import task_routers

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield
app = FastAPI(title="your_orders_maalik", lifespan=lifespan)
app.include_router(task_routers.router, prefix="/api/v1")
