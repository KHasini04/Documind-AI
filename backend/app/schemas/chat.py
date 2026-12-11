"""Schemas for document chat and grounded citations."""

from uuid import UUID
from pydantic import BaseModel, Field


class ChatCitationSchema(BaseModel):
    citation_id: int = Field(..., description="1-based citation identifier in brackets e.g. [1]")
    document_id: UUID
    chunk_id: str
    page_number: int | None = None
    source_kind: str
    source_index: int
    quote: str


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000, description="User's query")
    retrieval_method: str | None = Field(
        default="hybrid",
        description="Retrieval method preference: 'hybrid', 'bm25', or 'dense'. Defaults to hybrid.",
    )


class ChatResponse(BaseModel):
    document_id: UUID
    question: str
    answer: str
    citations: list[ChatCitationSchema] = Field(default_factory=list)
    retrieval_method_used: str
    insufficient_evidence: bool = False
    model_name: str
