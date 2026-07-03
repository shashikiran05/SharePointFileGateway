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


class UploadResponse(BaseModel):
    success: bool
    message: str
    file_name: str
    uploaded_to: str


class SearchResponse(BaseModel):
    success: bool
    count: int
    data: list[FileItem]


class RenameResponse(BaseModel):
    success: bool
    message: str
    old_name: str
    new_name: str


class DeleteResponse(BaseModel):
    success: bool
    message: str
    deleted_item: str