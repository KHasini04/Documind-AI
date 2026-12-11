from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

ProcessingStatus = Literal["uploaded", "processing", "completed", "failed"]


class DocumentResponse(BaseModel):
    id: UUID
    original_filename: str
    file_extension: str
    mime_type: str
    file_size_bytes: int
    processing_status: ProcessingStatus
    processing_error: str | None
    uploaded_at: datetime
    processed_at: datetime | None
    segment_count: int = 0
    page_count: int | None = None

    model_config = ConfigDict(from_attributes=True)


class DocumentSegmentResponse(BaseModel):
    ordinal: int
    text: str
    source_kind: str
    source_index: int
    page_number: int | None

    model_config = ConfigDict(from_attributes=True)


class DocumentContentResponse(BaseModel):
    id: UUID
    processing_status: ProcessingStatus
    processing_error: str | None
    segments: list[DocumentSegmentResponse]
