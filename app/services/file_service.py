from pathlib import Path
from app.config import STORAGE_PATH
from app.utils.logger import logger


class FileService:

    def __init__(self):
        self.storage_path = Path(STORAGE_PATH)

    def list_files_and_folders(self):
        """
        Returns all files and folders present in storage directory.
        """

        logger.info(f"Reading storage path: {self.storage_path}")

        if not self.storage_path.exists():
            logger.error("Storage directory not found.")
            return []

        items = []

        for item in self.storage_path.iterdir():

            items.append(
                {
                    "name": item.name,
                    "type": "Folder" if item.is_dir() else "File",
                    "size": item.stat().st_size,
                    "path": str(item)
                }
            )

        logger.info(f"Found {len(items)} items.")

        return items