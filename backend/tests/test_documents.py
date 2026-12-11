from io import BytesIO
from pathlib import Path
from uuid import UUID, uuid4

import pymupdf
import pytest
from docx import Document as DocxDocument
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.core.config import get_settings
from app.db.session import get_db
from app.models import Document, DocumentIndexingJob, DocumentSegment
from app.modules.documents.errors import StorageError
from app.modules.documents.processing import process_document
from app.modules.documents.storage import LocalDocumentStorage

PDF_MIME = "application/pdf"
DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


def test_storage_refuses_frontend_public_directory() -> None:
    frontend_public = Path(__file__).resolve().parents[2] / "frontend" / "public" / "uploads"
    with pytest.raises(StorageError):
        LocalDocumentStorage(frontend_public)


@pytest.fixture
def document_environment(
    client: TestClient, monkeypatch: pytest.MonkeyPatch, tmp_path
) -> TestClient:
    monkeypatch.setenv("DOCUMENT_STORAGE_DIR", str(tmp_path / "private-documents"))
    monkeypatch.setenv("MAX_UPLOAD_SIZE_BYTES", "1048576")
    get_settings.cache_clear()
    return client


def create_account(client: TestClient, email: str) -> tuple[dict[str, str], str]:
    origin = {"Origin": get_settings().frontend_origin}
    password = "synthetic-document-test-passphrase"
    response = client.post(
        "/api/v1/auth/register",
        headers=origin,
        json={"full_name": "Synthetic Owner", "email": email, "password": password},
    )
    assert response.status_code == 201
    response = client.post(
        "/api/v1/auth/login",
        headers=origin,
        json={"email": email, "password": password},
    )
    assert response.status_code == 200
    return {**origin, "Authorization": f"Bearer {response.json()['access_token']}"}, password


def pdf_bytes(*pages: str, password: str | None = None) -> bytes:
    document = pymupdf.open()
    for text in pages:
        page = document.new_page()
        page.insert_text((72, 72), text)
    options = {}
    if password:
        options = {
            "encryption": pymupdf.PDF_ENCRYPT_AES_256,
            "owner_pw": "synthetic-owner-secret",
            "user_pw": password,
        }
    output = document.tobytes(**options)
    document.close()
    return output


def docx_bytes() -> bytes:
    document = DocxDocument()
    document.add_paragraph("First DOCX paragraph.")
    table = document.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "Table left"
    table.cell(0, 1).text = "Table right"
    document.add_paragraph("Last DOCX paragraph.")
    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def db_count(client: TestClient, model: type) -> int:
    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    try:
        return db.scalar(select(func.count()).select_from(model)) or 0
    finally:
        db_generator.close()


def test_pdf_upload_extracts_text_and_keeps_page_provenance(
    document_environment: TestClient, tmp_path
) -> None:
    client = document_environment
    headers, _ = create_account(client, "pdf-owner@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("pages.pdf", pdf_bytes("First page text", "Second page text"), PDF_MIME)},
    )
    assert response.status_code == 202
    assert response.json()["processing_status"] == "uploaded"
    document_id = response.json()["id"]
    detail = client.get(f"/api/v1/documents/{document_id}", headers=headers).json()
    assert detail["processing_status"] == "completed"
    assert detail["segment_count"] == 2
    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    try:
        jobs = db.scalars(
            select(DocumentIndexingJob).where(DocumentIndexingJob.document_id == UUID(document_id))
        ).all()
        assert len(jobs) == 1
        assert jobs[0].status == "pending"
        assert jobs[0].pipeline_version == "chunk-v1"
    finally:
        db_generator.close()
    content = client.get(f"/api/v1/documents/{document_id}/content", headers=headers).json()
    assert [segment["page_number"] for segment in content["segments"]] == [1, 2]
    assert "Second page text" in content["segments"][1]["text"]
    owner_id = client.get("/api/v1/auth/me", headers=headers).json()["id"]
    process_document(UUID(document_id), UUID(owner_id))
    assert (
        client.get(f"/api/v1/documents/{document_id}", headers=headers).json()["segment_count"] == 2
    )
    assert db_count(client, DocumentIndexingJob) == 1


def test_docx_upload_extracts_paragraphs_and_table_rows(document_environment: TestClient) -> None:
    client = document_environment
    headers, _ = create_account(client, "docx-owner@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("notes.docx", docx_bytes(), DOCX_MIME)},
    )
    assert response.status_code == 202
    content = client.get(
        f"/api/v1/documents/{response.json()['id']}/content", headers=headers
    ).json()
    assert content["processing_status"] == "completed"
    assert [segment["source_kind"] for segment in content["segments"]] == [
        "docx_paragraph",
        "docx_table_row",
        "docx_paragraph",
    ]
    assert all(segment["page_number"] is None for segment in content["segments"])
    assert "Table left | Table right" in content["segments"][1]["text"]


def test_txt_upload_preserves_line_order_without_page_numbers(
    document_environment: TestClient,
) -> None:
    client = document_environment
    headers, _ = create_account(client, "txt-owner@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("notes.txt", b"First line\n\nSecond line\n", "text/plain")},
    )
    assert response.status_code == 202
    content = client.get(
        f"/api/v1/documents/{response.json()['id']}/content", headers=headers
    ).json()
    assert [segment["source_index"] for segment in content["segments"]] == [1, 3]
    assert all(segment["page_number"] is None for segment in content["segments"])


def test_txt_upload_accepts_detectable_legacy_encoding(document_environment: TestClient) -> None:
    client = document_environment
    headers, _ = create_account(client, "encoding-owner@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("legacy.txt", "R\u00e9sum\u00e9 text".encode("cp1252"), "text/plain")},
    )
    assert response.status_code == 202
    content = client.get(
        f"/api/v1/documents/{response.json()['id']}/content", headers=headers
    ).json()
    assert content["segments"][0]["text"] == "R\u00e9sum\u00e9 text"


@pytest.mark.parametrize(
    ("filename", "content", "mime_type", "expected_status"),
    [
        ("payload.exe", b"not supported", "application/octet-stream", 415),
        ("empty.txt", b"", "text/plain", 400),
        ("mismatch.pdf", b"plain text", "text/plain", 415),
        ("fake.pdf", b"not a PDF", PDF_MIME, 415),
        ("../unsafe.txt", b"content", "text/plain", 400),
        ("too-large.txt", b"x" * (1024 * 1024 + 1), "text/plain", 413),
    ],
    ids=[
        "unsupported-extension",
        "empty-file",
        "mime-mismatch",
        "bad-signature",
        "unsafe-name",
        "oversize",
    ],
)
def test_invalid_uploads_are_rejected_without_leaving_files(
    document_environment: TestClient,
    tmp_path,
    filename: str,
    content: bytes,
    mime_type: str,
    expected_status: int,
) -> None:
    client = document_environment
    headers, _ = create_account(client, f"invalid-{uuid4().hex}@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": (filename, content, mime_type)},
    )
    assert response.status_code == expected_status
    storage_root = tmp_path / "private-documents"
    if storage_root.exists():
        assert not [path for path in storage_root.rglob("*") if path.is_file()]


def test_corrupt_and_encrypted_pdfs_receive_safe_processing_errors(
    document_environment: TestClient,
) -> None:
    client = document_environment
    headers, _ = create_account(client, "pdf-errors@example.com")
    for filename, payload, expected_message in [
        ("corrupt.pdf", b"%PDF-1.7\nnot a valid PDF body", "corrupted or could not be read"),
        (
            "locked.pdf",
            pdf_bytes("Encrypted text", password="synthetic-pass"),
            "Password-protected",
        ),
    ]:
        response = client.post(
            "/api/v1/documents",
            headers=headers,
            files={"file": (filename, payload, PDF_MIME)},
        )
        assert response.status_code == 202
        content = client.get(
            f"/api/v1/documents/{response.json()['id']}/content", headers=headers
        ).json()
        assert content["processing_status"] == "failed"
        assert expected_message in content["processing_error"]
        assert "Traceback" not in content["processing_error"]


def test_pdf_with_no_extractable_text_is_marked_failed(document_environment: TestClient) -> None:
    client = document_environment
    headers, _ = create_account(client, "blank-pdf@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("blank.pdf", pdf_bytes(" "), PDF_MIME)},
    )
    assert response.status_code == 202
    content = client.get(
        f"/api/v1/documents/{response.json()['id']}/content", headers=headers
    ).json()
    assert content["processing_status"] == "failed"
    assert "No extractable text" in content["processing_error"]


def test_document_routes_require_authentication(document_environment: TestClient) -> None:
    client = document_environment
    assert client.get("/api/v1/documents").status_code == 401
    assert (
        client.post(
            "/api/v1/documents",
            files={"file": ("note.txt", b"text", "text/plain")},
        ).status_code
        == 401
    )


def test_users_cannot_read_download_or_delete_each_others_documents(
    document_environment: TestClient,
) -> None:
    client = document_environment
    owner_headers, _ = create_account(client, "owner-a@example.com")
    other_headers, _ = create_account(client, "owner-b@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=owner_headers,
        files={"file": ("private.txt", b"Owner A private text", "text/plain")},
    )
    document_id = response.json()["id"]

    assert client.get(f"/api/v1/documents/{document_id}", headers=other_headers).status_code == 404
    assert (
        client.get(f"/api/v1/documents/{document_id}/content", headers=other_headers).status_code
        == 404
    )
    assert (
        client.get(f"/api/v1/documents/{document_id}/file", headers=other_headers).status_code
        == 404
    )
    assert (
        client.delete(f"/api/v1/documents/{document_id}", headers=other_headers).status_code == 404
    )
    content = client.get(f"/api/v1/documents/{document_id}/content", headers=owner_headers)
    assert content.status_code == 200
    assert "Owner A private text" in content.text
    downloaded = client.get(f"/api/v1/documents/{document_id}/file", headers=owner_headers)
    assert downloaded.status_code == 200
    assert downloaded.content == b"Owner A private text"
    assert "attachment" in downloaded.headers["content-disposition"]


def test_delete_removes_original_and_extracted_segments(
    document_environment: TestClient, tmp_path
) -> None:
    client = document_environment
    headers, _ = create_account(client, "delete-owner@example.com")
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("remove.txt", b"text to remove", "text/plain")},
    )
    document_id = response.json()["id"]
    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    document = db.get(Document, UUID(document_id))
    assert document is not None
    storage_key = document.storage_key
    storage_root = tmp_path / "private-documents"
    assert LocalDocumentStorage(storage_root).path_for_key(storage_key).is_file()
    assert (
        db.scalar(
            select(func.count())
            .select_from(DocumentSegment)
            .where(DocumentSegment.document_id == document.id)
        )
        == 1
    )
    db_generator.close()

    deleted = client.delete(f"/api/v1/documents/{document_id}", headers=headers)
    assert deleted.status_code == 204
    assert client.get(f"/api/v1/documents/{document_id}", headers=headers).status_code == 404
    assert not LocalDocumentStorage(storage_root).path_for_key(storage_key).exists()
    assert db_count(client, Document) == 0
    assert db_count(client, DocumentSegment) == 0
