from fastapi import FastAPI

from app.config import APP_NAME, APP_VERSION
from app.api.routes import router
from app.utils.logger import logger

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Backend API for managing files from Local Storage and SharePoint"
)

app.include_router(router)
logger.info("====================================")
logger.info("Application Started Successfully")
logger.info("====================================")

logger.info("SharePoint File Gateway Started Successfully")