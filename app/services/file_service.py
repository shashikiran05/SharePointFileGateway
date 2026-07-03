from pathlib import Path

from app.config import STORAGE_PATH
from app.utils.logger import logger
from app.exceptions.custom_exceptions import (
    FolderNotFoundException,
    InvalidPathException
)


class FileService:
    """
    Service class responsible for file and folder operations.

    Currently uses local storage.
    Later this implementation will be replaced with
    Microsoft Graph API for SharePoint.
    """

    def __init__(self):
        # Resolve the absolute storage path
        self.storage_path = Path(STORAGE_PATH).resolve()

    def list_files_and_folders(self, path: str = ""):
        """
        List all files and folders inside the given directory.

        Parameters:
            path (str): Relative path inside storage directory.

        Returns:
            list: List of files and folders.

        Raises:
            InvalidPathException
            FolderNotFoundException
        """

        # Create requested path
        target_path = (self.storage_path / path).resolve()

        logger.info(f"Requested Path : {target_path}")

        # -------------------------------------------------------
        # Security Check
        # Prevent directory traversal attacks
        # Example:
        # ../../Windows/System32
        # -------------------------------------------------------
        if not str(target_path).startswith(str(self.storage_path)):
            logger.warning("Directory traversal attempt detected.")
            raise InvalidPathException()

        # Folder does not exist
        if not target_path.exists():
            logger.warning(f"Folder not found : {path}")
            raise FolderNotFoundException(path)

        # Path is not a directory
        if not target_path.is_dir():
            logger.warning(f"Not a directory : {path}")
            raise FolderNotFoundException(path)

        items = []

        # Read all files and folders
        for item in target_path.iterdir():

            items.append(
                {
                    "name": item.name,
                    "type": "Folder" if item.is_dir() else "File",
                    "size": item.stat().st_size,
                    "path": str(item.relative_to(self.storage_path))
                }
            )

        logger.info(f"Found {len(items)} items.")

        return items