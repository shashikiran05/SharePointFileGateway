class FolderNotFoundException(Exception):
    def __init__(self, path: str):
        self.path = path
        self.message = f"Folder '{path}' not found."
        super().__init__(self.message)


class InvalidPathException(Exception):
    def __init__(self):
        self.message = "Invalid folder path."
        super().__init__(self.message)