from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ExtractedItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    document_id: UUID
    item_type: str
    title: str
    description: str | None = None
    action_required: str | None = None
    entities: list[dict[str, Any]] | None = None
    raw_date_str: str | None = None
    normalized_date: datetime | None = None
    has_explicit_time: bool = False
    is_ambiguous: bool = False
    requires_confirmation: bool = False
    ambiguity_reason: str | None = None
    is_confirmed: bool = True
    chunk_id: str | None = None
    page_number: int | None = None
    supporting_quote: str | None = None
    created_at: datetime


class UpdateExtractedItemPayload(BaseModel):
    title: str | None = None
    description: str | None = None
    normalized_date: datetime | None = None
    action_required: str | None = None
    is_confirmed: bool | None = None


class DocumentIntelligenceListResponse(BaseModel):
    document_id: UUID
    items: list[ExtractedItemResponse]
    total: int
    extraction_method: str = "gemini"
    extraction_notes: str | None = None
