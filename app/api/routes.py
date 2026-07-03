from fastapi import APIRouter
from app.utils.logger import logger

router = APIRouter()


@router.get("/")
def root():
    logger.info("Root API called")
    return {
        "message": "Welcome to SharePoint File Gateway"
    }


@router.get("/health")
def health():
    logger.info("Health API called")
    return {
        "status": "Healthy"
    }

@router.get("/about")
def about():
    logger.info("About API called")
    return {
        "application": "SharePoint File Gateway",
        "version": "1.0",
        "developer": "Shashi"
    }


@router.get("/greet")
def greet():
    logger.info("Greet API called")
    return {
        "message": "Welcome Shashi!"
    }