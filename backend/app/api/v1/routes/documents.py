import asyncio
import re
from pathlib import PurePath
from urllib.parse import quote
from uuid import UUID, uuid4

from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile, status
from fastapi.responses import Response, StreamingResponse
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import get_current_user
from app.core.config import Settings, get_settings
from app.db.session import get_db
from app.models import Document, DocumentSegment, User
from app.modules.activity.service import record_document_event
from app.modules.documents.errors import (
    EmptyDocumentError,
    InvalidDocumentError,
    StorageError,
    UnsupportedDocumentError,
    UploadTooLargeError,
)
from app.modules.documents.processing import process_document
from app.modules.documents.storage import MIME_TYPES, create_document_storage
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.vector_store import VectorStoreError
from app.schemas.documents import (
    DocumentContentResponse,
    DocumentResponse,
    DocumentSegmentResponse,
)

router = APIRouter(prefix="/documents")
_safe_filename_controls = re.compile(r"[\x00-\x1f\x7f]")


def _filename_and_extension(upload: UploadFile) -> tuple[str, str, str]:
    filename = (upload.filename or "").strip()
    if (
        not filename
        or len(filename) > 255
        or "/" in filename
        or "\\" in filename
        or _safe_filename_controls.search(filename)
    ):
        raise InvalidDocumentError("Provide a valid filename without path separators.")
    extension = PurePath(filename).suffix.lower().lstrip(".")
    if extension not in MIME_TYPES:
        raise UnsupportedDocumentError("Only PDF, DOCX and TXT files are supported.")
    mime_type = (upload.content_type or "").split(";", maxsplit=1)[0].strip().lower()
    if mime_type != MIME_TYPES[extension]:
        raise UnsupportedDocumentError("The file media type does not match its extension.")
    return filename, extension, mime_type


def _document_response(
    document: Document, segment_count: int = 0, page_count: int | None = None
) -> DocumentResponse:
    return DocumentResponse.model_validate(document).model_copy(
        update={"segment_count": segment_count, "page_count": page_count}
    )


def _owned_document(db: Session, user_id: UUID, document_id: UUID) -> Document:
    document = db.scalar(
        select(Document).where(Document.id == document_id, Document.user_id == user_id)
    )
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found.")
    return document


def _stream_and_close(source):
    try:
        while chunk := source.read(64 * 1024):
            yield chunk
    finally:
        source.close()


@router.post(
    "",
    response_model=DocumentResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> DocumentResponse:
    try:
        filename, extension, mime_type = _filename_and_extension(file)
    except UnsupportedDocumentError as error:
        raise HTTPException(status_code=415, detail=str(error)) from error
    except InvalidDocumentError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    if file.size is not None and file.size > settings.max_upload_size_bytes:
        raise HTTPException(status_code=413, detail="The file exceeds the configured upload limit.")

    document_id = uuid4()
    storage = create_document_storage(settings)
    try:
        storage_key, file_size = await asyncio.to_thread(
            storage.put,
            owner_id=user.id,
            document_id=document_id,
            extension=extension,
            source=file.file,
            max_bytes=settings.max_upload_size_bytes,
        )
    except UploadTooLargeError as error:
        raise HTTPException(status_code=413, detail=str(error)) from error
    except EmptyDocumentError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except (InvalidDocumentError, UnsupportedDocumentError) as error:
        raise HTTPException(status_code=415, detail=str(error)) from error
    except StorageError as error:
        raise HTTPException(
            status_code=500, detail="The document could not be stored safely."
        ) from error

    document = Document(
        id=document_id,
        user_id=user.id,
        original_filename=filename,
        storage_key=storage_key,
        file_extension=extension,
        mime_type=mime_type,
        file_size_bytes=file_size,
    )
    try:
        db.add(document)
        record_document_event(
            db,
            user_id=user.id,
            document_id=document.id,
            document_name=filename,
            event_type="document_uploaded",
        )
        db.commit()
        db.refresh(document)
    except Exception as error:
        db.rollback()
        storage.delete(storage_key)
        raise HTTPException(
            status_code=500, detail="The document could not be recorded."
        ) from error

    background_tasks.add_task(process_document, document.id, user.id)
    return _document_response(document)


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[DocumentResponse]:
    rows = db.execute(
        select(Document, func.count(DocumentSegment.id), func.max(DocumentSegment.page_number))
        .outerjoin(DocumentSegment, DocumentSegment.document_id == Document.id)
        .where(Document.user_id == user.id)
        .group_by(Document.id)
        .order_by(Document.uploaded_at.desc())
    )
    return [
        _document_response(document, count, max_page)
        for document, count, max_page in rows
    ]


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DocumentResponse:
    document = _owned_document(db, user.id, document_id)
    row = db.execute(
        select(func.count(DocumentSegment.id), func.max(DocumentSegment.page_number)).where(
            DocumentSegment.document_id == document.id
        )
    ).one()
    count, max_page = row
    return _document_response(document, count or 0, max_page)


@router.get("/{document_id}/content", response_model=DocumentContentResponse)
def get_document_content(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DocumentContentResponse:
    document = _owned_document(db, user.id, document_id)
    segments = db.scalars(
        select(DocumentSegment)
        .where(DocumentSegment.document_id == document.id)
        .order_by(DocumentSegment.ordinal)
    ).all()
    return DocumentContentResponse(
        id=document.id,
        processing_status=document.processing_status,
        processing_error=document.processing_error,
        segments=[DocumentSegmentResponse.model_validate(segment) for segment in segments],
    )


@router.get("/{document_id}/file")
def download_document(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> StreamingResponse:
    document = _owned_document(db, user.id, document_id)
    try:
        source = create_document_storage(settings).open_read(document.storage_key)
    except StorageError as error:
        raise HTTPException(status_code=404, detail="Document file not found.") from error
    disposition = f"attachment; filename*=UTF-8''{quote(document.original_filename)}"
    return StreamingResponse(
        _stream_and_close(source),
        media_type=document.mime_type,
        headers={
            "X-Content-Type-Options": "nosniff",
            "Content-Disposition": disposition,
        },
    )


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: UUID,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> Response:
    document = db.scalar(
        select(Document)
        .where(Document.id == document_id, Document.user_id == user.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found.")
    try:
        ChromaVectorStore(settings).delete_document(document.id, owner_id=user.id)
    except VectorStoreError:
        raise HTTPException(
            status_code=503, detail="Document index cleanup failed. Retry deletion."
        ) from None
    storage = create_document_storage(settings)
    try:
        storage.delete(document.storage_key)
    except StorageError as error:
        raise HTTPException(
            status_code=500, detail="The document could not be removed from private storage."
        ) from error
    record_document_event(
        db,
        user_id=user.id,
        document_id=document.id,
        document_name=document.original_filename,
        event_type="document_deleted",
    )
    db.delete(document)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
