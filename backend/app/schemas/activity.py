from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

ActivityType = Literal[
    "document_uploaded",
    "document_processing_completed",
    "document_processing_failed",
    "document_deleted",
]


class ActivityEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    document_id: UUID
    document_name: str
    event_type: ActivityType
    title: str
    created_at: datetime


class ActivityPageResponse(BaseModel):
    items: list[ActivityEventResponse]
    limit: int
    offset: int
    total: int
