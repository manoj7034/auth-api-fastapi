# lib
import uvicorn
from app.utils.logger import logger
from fastapi import FastAPI
from app.routers import auth

app = FastAPI(title="Authentication API")
app.include_router(auth.router)

if __name__ == "__main__":
    logger.info("Starting uvicorn server")
    uvicorn.run(app, host="0.0.0.0", port=8000)