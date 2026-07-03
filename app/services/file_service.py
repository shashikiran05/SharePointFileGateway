from pathlib import Path
import shutil

from fastapi import UploadFile

from app.config import STORAGE_PATH
from app.utils.logger import logger

from app.exceptions.custom_exceptions import (
    FolderNotFoundException,
    InvalidPathException,
    FileAlreadyExistsException,
    InvalidNameException
)


class FileService:
    """
    Service class responsible for all file operations.

    Current Backend:
        Local Storage

    Future Backend:
        Microsoft SharePoint (Graph API)
    """

    def __init__(self):
        self.storage_path = Path(STORAGE_PATH).resolve()

    # ----------------------------------------------------
    # List Files
    # ----------------------------------------------------

    def list_files_and_folders(self, path: str = ""):

        target_path = (self.storage_path / path).resolve()

        logger.info(f"Requested Path : {target_path}")

        if not str(target_path).startswith(str(self.storage_path)):
            logger.warning("Directory traversal attempt detected.")
            raise InvalidPathException()

        if not target_path.exists():
            raise FolderNotFoundException(path)

        if not target_path.is_dir():
            raise FolderNotFoundException(path)

        items = []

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

    # ----------------------------------------------------
    # Download File
    # ----------------------------------------------------

    def get_file(self, path: str):

        target_path = (self.storage_path / path).resolve()

        logger.info(f"Download Request : {target_path}")

        if not str(target_path).startswith(str(self.storage_path)):
            raise InvalidPathException()

        if not target_path.exists():
            raise FolderNotFoundException(path)

        if not target_path.is_file():
            raise FolderNotFoundException(path)

        logger.info(f"Downloading file : {target_path.name}")

        return target_path

    # ----------------------------------------------------
    # Upload File
    # ----------------------------------------------------

    def upload_file(self, file: UploadFile, path: str = ""):

        target_folder = (self.storage_path / path).resolve()

        logger.info(f"Upload Request : {target_folder}")

        if not str(target_folder).startswith(str(self.storage_path)):
            raise InvalidPathException()

        if not target_folder.exists():
            raise FolderNotFoundException(path)

        destination = target_folder / file.filename

        if destination.exists():
            raise FileAlreadyExistsException(file.filename)

        with open(destination, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        logger.info(f"Uploaded : {destination.name}")

        return {
            "success": True,
            "message": "File uploaded successfully.",
            "file_name": file.filename,
            "uploaded_to": str(destination.relative_to(self.storage_path))
        }

    # ----------------------------------------------------
    # Search Files
    # ----------------------------------------------------

    def search_files(self, keyword: str):

        logger.info(f"Searching : {keyword}")

        results = []

        keyword = keyword.lower()

        for item in self.storage_path.rglob("*"):

            if keyword in item.name.lower():

                results.append(
                    {
                        "name": item.name,
                        "type": "Folder" if item.is_dir() else "File",
                        "size": item.stat().st_size,
                        "path": str(item.relative_to(self.storage_path))
                    }
                )

        logger.info(f"Search completed. {len(results)} result(s).")

        return results

    # ----------------------------------------------------
    # Rename File / Folder
    # ----------------------------------------------------

    def rename_item(self, path: str, new_name: str):

        logger.info(f"Rename Request : {path} -> {new_name}")

        if not new_name.strip():
            raise InvalidNameException()

        source = (self.storage_path / path).resolve()

        if not str(source).startswith(str(self.storage_path)):
            raise InvalidPathException()

        if not source.exists():
            raise FolderNotFoundException(path)

        destination = source.parent / new_name

        if destination.exists():
            raise FileAlreadyExistsException(new_name)

        source.rename(destination)

        logger.info(f"Renamed '{source.name}' to '{destination.name}'")

        return {
            "success": True,
            "message": "Renamed successfully.",
            "old_name": source.name,
            "new_name": destination.name
        }

    # ----------------------------------------------------
    # Delete File / Folder
    # ----------------------------------------------------

    def delete_item(self, path: str):

        logger.info(f"Delete Request : {path}")

        target = (self.storage_path / path).resolve()

        # Security check
        if not str(target).startswith(str(self.storage_path)):
            raise InvalidPathException()

        # Exists?
        if not target.exists():
            raise FolderNotFoundException(path)

        deleted_item = str(target.relative_to(self.storage_path))

        # Delete File
        if target.is_file():

            target.unlink()

            logger.info(f"File deleted : {deleted_item}")

        # Delete Folder
        else:

            shutil.rmtree(target)

            logger.info(f"Folder deleted : {deleted_item}")

        return {
            "success": True,
            "message": "Deleted successfully.",
            "deleted_item": deleted_item
        }