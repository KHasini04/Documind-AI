"""Document intelligence API routes."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import get_current_user
from app.api.v1.routes.chat import get_generation_provider
from app.db.session import get_db
from app.models.document import Document
from app.models.intelligence import ExtractedItem
from app.models.user import User
from app.modules.intelligence.extraction import extract_document_intelligence
from app.modules.rag.generation import GenerationProvider
from app.schemas.intelligence import (
    DocumentIntelligenceListResponse,
    ExtractedItemResponse,
    UpdateExtractedItemPayload,
)

router = APIRouter(prefix="/documents/{document_id}/intelligence")


def _get_user_document(document_id: UUID, user_id: UUID, db: Session) -> Document:
    document = db.scalar(
        select(Document).where(Document.id == document_id, Document.user_id == user_id)
    )
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found or access denied.",
        )
    return document


@router.post(
    "/extract",
    response_model=DocumentIntelligenceListResponse,
    status_code=status.HTTP_200_OK,
)
def extract_intelligence_endpoint(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    provider: GenerationProvider = Depends(get_generation_provider),
) -> DocumentIntelligenceListResponse:
    """Extracts deadlines, events, dates, action items, and entities from document chunks."""
    document = _get_user_document(document_id, user.id, db)
    try:
        items = extract_document_intelligence(db, document, user.id, provider)
    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Intelligence extraction failed: {str(exc)}",
        ) from exc
    method = getattr(items, "extraction_method", "gemini")
    notes = getattr(items, "extraction_notes", None)
    return DocumentIntelligenceListResponse(
        document_id=document.id,
        items=[ExtractedItemResponse.model_validate(it) for it in items],
        total=len(items),
        extraction_method=method,
        extraction_notes=notes,
    )


@router.get(
    "",
    response_model=DocumentIntelligenceListResponse,
    status_code=status.HTTP_200_OK,
)
def list_document_intelligence(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DocumentIntelligenceListResponse:
    """Retrieves all extracted intelligence items for an authorized document."""
    document = _get_user_document(document_id, user.id, db)
    items = db.scalars(
        select(ExtractedItem)
        .where(ExtractedItem.document_id == document.id, ExtractedItem.user_id == user.id)
        .order_by(ExtractedItem.normalized_date.asc().nulls_last(), ExtractedItem.created_at.asc())
    ).all()

    extraction_method = "gemini"
    extraction_notes = None
    if items:
        if any("Identified organization in page" in (it.description or "") for it in items):
            extraction_method = "heuristic_fallback"
            extraction_notes = "Extracted using rule-based heuristic extraction."
        else:
            extraction_notes = f"Retrieved {len(items)} extracted items."
    else:
        extraction_notes = "No intelligence items extracted yet."

    return DocumentIntelligenceListResponse(
        document_id=document.id,
        items=[ExtractedItemResponse.model_validate(it) for it in items],
        total=len(items),
        extraction_method=extraction_method,
        extraction_notes=extraction_notes,
    )


@router.patch(
    "/{item_id}",
    response_model=ExtractedItemResponse,
    status_code=status.HTTP_200_OK,
)
def update_extracted_item(
    document_id: UUID,
    item_id: UUID,
    payload: UpdateExtractedItemPayload,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ExtractedItemResponse:
    """Allows user to confirm, correct, or refine an extracted date or entity."""
    _get_user_document(document_id, user.id, db)
    item = db.scalar(
        select(ExtractedItem).where(
            ExtractedItem.id == item_id,
            ExtractedItem.document_id == document_id,
            ExtractedItem.user_id == user.id,
        )
    )
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Intelligence item not found.",
        )

    if payload.title is not None:
        item.title = payload.title[:255]
    if payload.description is not None:
        item.description = payload.description
    if payload.normalized_date is not None:
        item.normalized_date = payload.normalized_date
        item.is_ambiguous = False
        item.requires_confirmation = False
    if payload.action_required is not None:
        item.action_required = payload.action_required
    if payload.is_confirmed is not None:
        item.is_confirmed = payload.is_confirmed
        if payload.is_confirmed:
            item.requires_confirmation = False

    db.commit()
    db.refresh(item)
    return ExtractedItemResponse.model_validate(item)
