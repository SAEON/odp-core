from typing import Any, Optional

from pydantic import BaseModel

from odp.const.db import SubmissionStatus


class SubmissionModelIn(BaseModel):
    user_id: Optional[str]
    data: dict[str, Any]
    status: Optional[SubmissionStatus]
    dataset_file_name: Optional[str]
    collection_id: Optional[str]
    schema_id: Optional[str]


class SubmissionListItemModel(BaseModel):
    id: int
    title: str
    status: SubmissionStatus


class ChunkedUploadInitIn(BaseModel):
    fileName: str
    fileSize: int
    chunkSize: int
    totalChunks: int


class ChunkedUploadInitOut(BaseModel):
    uploadId: str
    chunkSize: int
    totalChunks: int
    uploadUrl: Optional[str] = None


class ChunkedUploadChunkOut(BaseModel):
    success: bool
    chunkIndex: int


class ChunkedUploadCompleteIn(BaseModel):
    uploadId: str
    fileName: str
    fileSize: int
    totalChunks: int


class ChunkedUploadCompleteOut(BaseModel):
    success: bool
    fileName: str
    fileSize: int
