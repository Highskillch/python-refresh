from fastapi import FastAPI
from database import Base, engine
from routers import routers_authors, routers_posts

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(routers_posts.router)
app.include_router(routers_authors.router)