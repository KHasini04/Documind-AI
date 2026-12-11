from uuid import UUID, uuid4

from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.core.config import get_settings
from app.db.session import get_db
from app.models import ActivityEvent, Document
from app.modules.documents.processing import process_document


def create_account(client: TestClient, email: str) -> dict[str, str]:
    origin = {"Origin": get_settings().frontend_origin}
    password = "synthetic-activity-test-passphrase"
    registered = client.post(
        "/api/v1/auth/register",
        headers=origin,
        json={"full_name": "Synthetic Activity Owner", "email": email, "password": password},
    )
    assert registered.status_code == 201
    logged_in = client.post(
        "/api/v1/auth/login", headers=origin, json={"email": email, "password": password}
    )
    assert logged_in.status_code == 200
    return {**origin, "Authorization": f"Bearer {logged_in.json()['access_token']}"}


def event_count(client: TestClient) -> int:
    generator = client.app.dependency_overrides[get_db]()
    db = next(generator)
    try:
        return db.scalar(select(func.count()).select_from(ActivityEvent)) or 0
    finally:
        generator.close()


def upload_text(client: TestClient, headers: dict[str, str], name: str) -> str:
    response = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": (name, f"content for {name}".encode(), "text/plain")},
    )
    assert response.status_code == 202
    return response.json()["id"]


def test_supported_upload_processing_failure_and_deletion_events(client: TestClient) -> None:
    headers = create_account(client, f"events-{uuid4().hex}@example.com")
    uploaded = upload_text(client, headers, "history.txt")

    activity = client.get("/api/v1/activity", headers=headers).json()
    assert activity["total"] == 2
    assert {item["event_type"] for item in activity["items"]} == {
        "document_uploaded",
        "document_processing_completed",
    }
    assert all(item["document_name"] == "history.txt" for item in activity["items"])

    failed = client.post(
        "/api/v1/documents",
        headers=headers,
        files={"file": ("broken.pdf", b"%PDF-1.7\ninvalid", "application/pdf")},
    )
    assert failed.status_code == 202
    failed_events = client.get(
        "/api/v1/activity", headers=headers, params={"search": "broken.pdf"}
    ).json()
    assert {item["event_type"] for item in failed_events["items"]} == {
        "document_uploaded",
        "document_processing_failed",
    }

    assert client.delete(f"/api/v1/documents/{uploaded}", headers=headers).status_code == 204
    deleted = client.get(
        "/api/v1/activity", headers=headers, params={"search": "history.txt"}
    ).json()
    assert {item["event_type"] for item in deleted["items"]} == {
        "document_uploaded",
        "document_processing_completed",
        "document_deleted",
    }
    assert all(item["document_name"] == "history.txt" for item in deleted["items"])


def test_activity_requires_authentication_and_is_owner_scoped(client: TestClient) -> None:
    owner = create_account(client, f"activity-owner-{uuid4().hex}@example.com")
    other = create_account(client, f"activity-other-{uuid4().hex}@example.com")
    upload_text(client, owner, "owner-secret-name.txt")
    upload_text(client, other, "other-secret-name.txt")

    assert client.get("/api/v1/activity").status_code == 401
    owner_items = client.get("/api/v1/activity", headers=owner).json()["items"]
    other_items = client.get("/api/v1/activity", headers=other).json()["items"]
    assert owner_items and all(x["document_name"] == "owner-secret-name.txt" for x in owner_items)
    assert other_items and all(x["document_name"] == "other-secret-name.txt" for x in other_items)


def test_activity_search_pagination_and_duplicate_processing_prevention(client: TestClient) -> None:
    headers = create_account(client, f"activity-pages-{uuid4().hex}@example.com")
    first_id = upload_text(client, headers, "alpha-note.txt")
    upload_text(client, headers, "beta-note.txt")

    first_page = client.get(
        "/api/v1/activity", headers=headers, params={"limit": 2, "offset": 0}
    ).json()
    second_page = client.get(
        "/api/v1/activity", headers=headers, params={"limit": 2, "offset": 2}
    ).json()
    assert first_page["total"] == 4
    assert len(first_page["items"]) == len(second_page["items"]) == 2
    assert {x["id"] for x in first_page["items"]}.isdisjoint(
        {x["id"] for x in second_page["items"]}
    )
    search = client.get("/api/v1/activity", headers=headers, params={"search": "alpha-note"}).json()
    assert search["total"] == 2
    assert all(x["document_name"] == "alpha-note.txt" for x in search["items"])
    searched_title = client.get(
        "/api/v1/activity", headers=headers, params={"search": "processing completed"}
    ).json()
    assert searched_title["total"] == 2
    assert all(
        item["event_type"] == "document_processing_completed" for item in searched_title["items"]
    )

    generator = client.app.dependency_overrides[get_db]()
    db = next(generator)
    document = db.get(Document, UUID(first_id))
    document_id, owner_id = document.id, document.user_id
    generator.close()
    before = event_count(client)
    process_document(document_id, owner_id)
    assert event_count(client) == before


def test_activity_limit_is_bounded(client: TestClient) -> None:
    headers = create_account(client, f"activity-limit-{uuid4().hex}@example.com")
    assert client.get("/api/v1/activity?limit=101", headers=headers).status_code == 422
    assert client.get("/api/v1/activity?offset=-1", headers=headers).status_code == 422
