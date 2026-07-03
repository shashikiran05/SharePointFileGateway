from fastapi import FastAPI

from app.config import APP_NAME, APP_VERSION
from app.api.routes import router
from app.utils.logger import logger

from app.exceptions.custom_exceptions import (
    FolderNotFoundException,
    InvalidPathException
)

from app.exceptions.handlers import (
    folder_not_found_handler,
    invalid_path_handler
)

from app.exceptions.custom_exceptions import (
    FolderNotFoundException,
    InvalidPathException,
    FileAlreadyExistsException,
    InvalidNameException
)

from app.exceptions.handlers import (
    folder_not_found_handler,
    invalid_path_handler,
    file_already_exists_handler,
    invalid_name_handler
)
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Backend API for managing files from Local Storage and SharePoint"
)

app.include_router(router)

# Register Exception Handlers
app.add_exception_handler(
    FolderNotFoundException,
    folder_not_found_handler
)

app.add_exception_handler(
    InvalidPathException,
    invalid_path_handler
)

app.add_exception_handler(
    FolderNotFoundException,
    folder_not_found_handler
)

app.add_exception_handler(
    InvalidPathException,
    invalid_path_handler
)

app.add_exception_handler(
    FileAlreadyExistsException,
    file_already_exists_handler
)

app.add_exception_handler(
    InvalidNameException,
    invalid_name_handler
)

logger.info("====================================")
logger.info("Application Started Successfully")
logger.info("====================================")
logger.info("SharePoint File Gateway Started Successfully")