from fastapi import FastAPI
from app.routers import auth, users, posts
from app import models
from app.database import engine

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Order of routers determines Swagger UI order
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)
