class FolderNotFoundException(Exception):
    def __init__(self, path: str):
        self.path = path
        self.message = f"Folder '{path}' not found."
        super().__init__(self.message)


class InvalidPathException(Exception):
    def __init__(self):
        self.message = "Invalid folder path."
        super().__init__(self.message)


class FileAlreadyExistsException(Exception):
    def __init__(self, name: str):
        self.name = name
        self.message = f"'{name}' already exists."
        super().__init__(self.message)


class InvalidNameException(Exception):
    def __init__(self):
        self.message = "New file/folder name cannot be empty."
        super().__init__(self.message)