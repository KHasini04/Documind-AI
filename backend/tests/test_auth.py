from datetime import UTC, datetime, timedelta

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.core.security import password_hash
from app.db.session import get_db
from app.models import User

PASSWORD = "synthetic-test-passphrase-never-used-elsewhere"
COOKIE = "documind_refresh"


def register(client: TestClient, origin: dict[str, str], email: str = "person@example.com"):
    return client.post(
        "/api/v1/auth/register",
        headers=origin,
        json={"full_name": "  Test   Person ", "email": email, "password": PASSWORD},
    )


def login(client: TestClient, origin: dict[str, str], email: str = "person@example.com"):
    return client.post(
        "/api/v1/auth/login",
        headers=origin,
        json={"email": email, "password": PASSWORD},
    )


def test_registration_normalizes_email_and_hashes_password(
    client: TestClient, origin: dict[str, str]
) -> None:
    response = register(client, origin, "Person@Example.COM")
    assert response.status_code == 201
    assert response.json()["email"] == "person@example.com"
    assert response.json()["full_name"] == "Test Person"
    assert "password_hash" not in response.json()

    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    user = db.scalar(select(User).where(User.email == "person@example.com"))
    assert user is not None
    assert user.password_hash != PASSWORD
    assert password_hash.verify(PASSWORD, user.password_hash)
    db_generator.close()


def test_duplicate_registration_is_rejected(client: TestClient, origin: dict[str, str]) -> None:
    assert register(client, origin).status_code == 201
    response = register(client, origin, "PERSON@example.com")
    assert response.status_code == 409


@pytest.mark.parametrize(
    "payload",
    [
        {"full_name": "Person", "email": "not-an-email", "password": PASSWORD},
        {"full_name": "Person", "email": "person@example.com", "password": "short"},
        {"full_name": "   ", "email": "person@example.com", "password": PASSWORD},
    ],
)
def test_invalid_registration_data_is_rejected(
    client: TestClient, origin: dict[str, str], payload: dict[str, str]
) -> None:
    assert client.post("/api/v1/auth/register", headers=origin, json=payload).status_code == 422


def test_login_sets_http_only_cookie_and_returns_safe_user(
    client: TestClient, origin: dict[str, str]
) -> None:
    register(client, origin)
    response = login(client, origin)
    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["expires_in"] <= 15 * 60
    assert "password_hash" not in data["user"]
    cookie = response.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie
    assert "secure" not in cookie
    db_generator = client.app.dependency_overrides[get_db]()
    db = next(db_generator)
    user = db.scalar(select(User).where(User.email == "person@example.com"))
    assert user is not None and user.last_login_at is not None
    db_generator.close()


def test_incorrect_password_and_unknown_user_use_generic_message(
    client: TestClient, origin: dict[str, str]
) -> None:
    register(client, origin)
    wrong = client.post(
        "/api/v1/auth/login",
        headers=origin,
        json={"email": "person@example.com", "password": "wrong-password-value"},
    )
    unknown = client.post(
        "/api/v1/auth/login",
        headers=origin,
        json={"email": "unknown@example.com", "password": "wrong-password-value"},
    )
    assert wrong.status_code == unknown.status_code == 401
    assert wrong.json() == unknown.json()


def test_me_requires_valid_active_access_token(client: TestClient, origin: dict[str, str]) -> None:
    assert client.get("/api/v1/auth/me").status_code == 401
    register(client, origin)
    response = login(client, origin)
    token = response.json()["access_token"]
    assert (
        client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"}).status_code
        == 200
    )
    assert (
        client.get("/api/v1/auth/me", headers={"Authorization": "Bearer invalid"}).status_code
        == 401
    )


def test_expired_access_token_is_rejected(
    client: TestClient, origin: dict[str, str], test_secret: str
) -> None:
    register(client, origin)
    login_response = login(client, origin)
    user_id = login_response.json()["user"]["id"]
    token = jwt.encode(
        {
            "sub": user_id,
            "sid": "00000000-0000-0000-0000-000000000001",
            "iat": datetime.now(UTC) - timedelta(minutes=3),
            "exp": datetime.now(UTC) - timedelta(minutes=1),
            "type": "access",
        },
        test_secret,
        algorithm="HS256",
    )
    response = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401


def test_logout_revokes_refresh_family_and_clears_cookie(
    client: TestClient, origin: dict[str, str]
) -> None:
    register(client, origin)
    login_response = login(client, origin)
    token = login_response.json()["access_token"]
    response = client.post("/api/v1/auth/logout", headers=origin)
    assert response.status_code == 204
    assert "max-age=0" in response.headers["set-cookie"].lower()
    assert (
        client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"}).status_code
        == 401
    )
    assert client.post("/api/v1/auth/refresh", headers=origin).status_code == 401


def test_refresh_rotates_token_and_rejects_revoked_token_reuse(
    client: TestClient, origin: dict[str, str]
) -> None:
    register(client, origin)
    initial = login(client, origin)
    old_cookie = initial.cookies.get(COOKIE)
    rotated = client.post("/api/v1/auth/refresh", headers=origin)
    assert rotated.status_code == 200
    new_cookie = rotated.cookies.get(COOKIE)
    assert old_cookie and new_cookie and old_cookie != new_cookie

    client.cookies.clear()
    client.cookies.set(COOKIE, old_cookie, path="/api/v1/auth")
    reused = client.post("/api/v1/auth/refresh", headers=origin)
    assert reused.status_code == 401
    active_token = rotated.json()["access_token"]
    assert (
        client.get(
            "/api/v1/auth/me", headers={"Authorization": f"Bearer {active_token}"}
        ).status_code
        == 401
    )


def test_profile_update_is_scoped_to_authenticated_user(
    client: TestClient, origin: dict[str, str]
) -> None:
    register(client, origin)
    first = login(client, origin).json()
    register(client, origin, "other@example.com")
    second = login(client, origin, "other@example.com").json()

    updated = client.patch(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {first['access_token']}"},
        json={"full_name": "Updated First Person"},
    )
    assert updated.status_code == 200
    assert updated.json()["full_name"] == "Updated First Person"
    other = client.get(
        "/api/v1/auth/me", headers={"Authorization": f"Bearer {second['access_token']}"}
    )
    assert other.json()["full_name"] == "Test Person"


def test_mutating_requests_reject_foreign_origin(client: TestClient) -> None:
    response = register(
        client,
        {"Origin": "https://attacker.invalid"},
    )
    assert response.status_code == 403


def test_authentication_fails_safely_without_signing_secret(
    client: TestClient, origin: dict[str, str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("AUTH_SECRET_KEY", "")
    from app.core.config import get_settings

    get_settings.cache_clear()
    response = register(client, origin)
    assert response.status_code == 503
    assert "AUTH_SECRET_KEY" in response.json()["detail"]
