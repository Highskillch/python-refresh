from database import engine, Base
from fastapi import FastAPI
from typing import Optional
from routers import routers_users, routers_tasks

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(routers_users.router)
app.include_router(routers_tasks.router)