from pydantic import BaseModel


class FileItem(BaseModel):
    name: str
    type: str
    size: int
    path: str


class FileListResponse(BaseModel):
    success: bool
    count: int
    data: list[FileItem]