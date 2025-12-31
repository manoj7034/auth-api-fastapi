from fastapi import FastAPI
from app.routers import auth

app = FastAPI(title="Authentication API")
app.include_router(auth.router)