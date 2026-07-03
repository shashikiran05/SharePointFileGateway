from fastapi import APIRouter, Query, UploadFile, File
from fastapi.responses import FileResponse

from app.utils.logger import logger
from app.services.file_service import FileService

from app.schemas.file_schema import (
    FileListResponse,
    UploadResponse,
    SearchResponse,
    RenameResponse,
    DeleteResponse
)

router = APIRouter()

file_service = FileService()


# ----------------------------------------------------
# Home
# ----------------------------------------------------

@router.get("/")
def root():
    logger.info("Root API called")
    return {
        "message": "Welcome to SharePoint File Gateway"
    }


# ----------------------------------------------------
# Health
# ----------------------------------------------------

@router.get("/health")
def health():
    logger.info("Health API called")
    return {
        "status": "Healthy"
    }


# ----------------------------------------------------
# About
# ----------------------------------------------------

@router.get("/about")
def about():
    logger.info("About API called")
    return {
        "application": "SharePoint File Gateway",
        "version": "1.0",
        "developer": "Shashi"
    }


# ----------------------------------------------------
# Greet
# ----------------------------------------------------

@router.get("/greet")
def greet():
    logger.info("Greet API called")
    return {
        "message": "Welcome Shashi!"
    }


# ----------------------------------------------------
# List Files
# ----------------------------------------------------

@router.get("/files", response_model=FileListResponse)
def get_files(path: str = Query(default="")):

    logger.info(f"Files API called : {path}")

    items = file_service.list_files_and_folders(path)

    return {
        "success": True,
        "count": len(items),
        "data": items
    }


# ----------------------------------------------------
# Download
# ----------------------------------------------------

@router.get("/download")
def download_file(path: str):

    logger.info(f"Download API called : {path}")

    file_path = file_service.get_file(path)

    return FileResponse(
        path=file_path,
        filename=file_path.name,
        media_type="application/octet-stream"
    )


# ----------------------------------------------------
# Upload
# ----------------------------------------------------

@router.post("/upload", response_model=UploadResponse)
def upload_file(
    file: UploadFile = File(...),
    path: str = Query(default="")
):

    logger.info(f"Upload API called : {file.filename}")

    return file_service.upload_file(file, path)


# ----------------------------------------------------
# Search
# ----------------------------------------------------

@router.get("/search", response_model=SearchResponse)
def search_files(name: str):

    logger.info(f"Search API called : {name}")

    results = file_service.search_files(name)

    return {
        "success": True,
        "count": len(results),
        "data": results
    }


# ----------------------------------------------------
# Rename
# ----------------------------------------------------

@router.put("/rename", response_model=RenameResponse)
def rename_item(
    path: str = Query(...),
    new_name: str = Query(...)
):

    logger.info(f"Rename API called : {path}")

    return file_service.rename_item(path, new_name)


# ----------------------------------------------------
# Delete
# ----------------------------------------------------

@router.delete("/delete", response_model=DeleteResponse)
def delete_item(path: str = Query(...)):

    logger.info(f"Delete API called : {path}")

    return file_service.delete_item(path)