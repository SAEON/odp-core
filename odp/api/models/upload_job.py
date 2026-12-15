from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from odp.const.db import UploadJobStatus, UploadTargetRepo


class UploadJobModelIn(BaseModel):
    submission_id: int
    target_repo: UploadTargetRepo
    destination_path: str = Field(..., description="Subfolder within the target repo's configured folder, e.g. '12'")
    file_path: str = Field(..., description="Path of the staged file, relative to the staging directory")
    file_name: str = Field(..., description="Name to save the file as at the destination")
    file_size: int = Field(..., ge=0, description="Expected size of the staged file in bytes")
    clear_destination: bool = False


class UploadJobModel(BaseModel):
    id: int
    submission_id: int
    target_repo: UploadTargetRepo
    destination_path: str
    staging_path: str
    file_name: str
    file_size: int
    sha256: str
    clear_destination: bool
    status: UploadJobStatus
    retry_count: int
    last_error: Optional[str]
    created_at: datetime
    updated_at: datetime
    uploaded_at: Optional[datetime]
