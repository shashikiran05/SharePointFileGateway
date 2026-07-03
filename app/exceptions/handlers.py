from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exceptions import (
    FolderNotFoundException,
    InvalidPathException
)


async def folder_not_found_handler(
    request: Request,
    exc: FolderNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "error": exc.message
        }
    )


async def invalid_path_handler(
    request: Request,
    exc: InvalidPathException
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": exc.message
        }
    )