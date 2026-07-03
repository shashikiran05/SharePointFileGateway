from fastapi import APIRouter

from app.utils.logger import logger
from app.services.file_service import FileService
from app.schemas.file_schema import FileListResponse
from fastapi import APIRouter, Query

router = APIRouter()

file_service = FileService()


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


@router.get("/files", response_model=FileListResponse)
def get_files(path: str = Query(default="")):

    logger.info(f"Files API called for path: {path}")

    items = file_service.list_files_and_folders(path)

    return {
        "success": True,
        "count": len(items),
        "data": items
    }