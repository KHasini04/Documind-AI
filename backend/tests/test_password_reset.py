from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest
from sqlalchemy import select
from test_dev_reset_password import NEW, OLD, seed, snapshot

from app.core.config import get_settings
from app.core.security import password_hash
from app.db.session import get_db
from app.models import AuthSession, PasswordReset, ResetRateBucket, User
from app.modules import email_delivery
from app.modules.password_reset import (
    InvalidReset,
    complete_reset,
    deliver_one,
    rate_allowed,
    request_reset,
    token_digest,
)


@pytest.fixture
def configured(client, monkeypatch):
    monkeypatch.setenv("EMAIL_PROVIDER", "resend")
    monkeypatch.setenv("RESEND_API_KEY", "synthetic-key-not-real")
    monkeypatch.setenv("EMAIL_FROM", "recovery@example.com")
    monkeypatch.setenv("PASSWORD_RESET_URL", "http://127.0.0.1:5173/reset-password")
    monkeypatch.setenv("FRONTEND_ORIGIN", "http://127.0.0.1:5173")
    monkeypatch.setenv("APP_ENV", "development")
    get_settings.cache_clear()
    yield get_settings()
    get_settings.cache_clear()


@pytest.fixture
def db(client):
    generator = client.app.dependency_overrides[get_db]()
    db = next(generator)
    yield db
    generator.close()


def issue(db, settings):
    request_reset(db, "person@example.com", settings)
    db.commit()
    sent = []
    assert deliver_one(db, settings, lambda s, e, t: sent.append((e, t))) == "accepted"
    db.commit()
    assert sent[0][0] == "person@example.com"
    return sent[0][1]


def test_request_is_generic_durable_and_does_not_claim_delivery(client, db, configured):
    seed(db)
    headers = {"Origin": configured.frontend_origin}
    known = client.post(
        "/api/v1/auth/forgot-password", json={"email": "PERSON@example.com"}, headers=headers
    )
    unknown = client.post(
        "/api/v1/auth/forgot-password", json={"email": "unknown@example.com"}, headers=headers
    )
    assert known.status_code == unknown.status_code == 202
    assert known.json() == unknown.json()
    assert "not a delivery confirmation" in known.json()["message"]
    assert known.headers["cache-control"] == "no-store"
    rows = list(db.scalars(select(PasswordReset)))
    assert len(rows) == 1 and rows[0].status == "pending" and rows[0].token_hash is None


def test_tokens_are_random_hashed_and_new_request_revokes_prior(db, configured):
    seed(db)
    first = issue(db, configured)
    second = issue(db, configured)
    assert len(first) == len(second) == 43 and first != second
    records = list(db.scalars(select(PasswordReset).order_by(PasswordReset.created_at)))
    assert records[0].status == "revoked" and records[0].token_hash is None
    assert records[1].token_hash == token_digest(second)
    assert first not in repr(snapshot(db)) and second not in repr(snapshot(db))
    with pytest.raises(InvalidReset):
        complete_reset(db, first, NEW)
    db.rollback()


def test_success_single_use_preserves_content_revokes_sessions(client, db, configured):
    owner = seed(db)
    token = issue(db, configured)
    before = snapshot(db)
    headers = {"Origin": configured.frontend_origin}
    response = client.post(
        "/api/v1/auth/reset-password", json={"token": token, "password": NEW}, headers=headers
    )
    assert response.status_code == 200
    assert token not in response.text and NEW not in response.text
    db.expire_all()
    assert password_hash.verify(NEW, db.get(User, owner).password_hash)
    assert not password_hash.verify(OLD, db.get(User, owner).password_hash)
    assert all(
        row.revoked_at
        for row in db.scalars(select(AuthSession).where(AuthSession.user_id == owner))
    )
    after = snapshot(db)
    for name in before:
        if name not in {"users", "auth_sessions", "password_resets", "password_reset_rate_buckets"}:
            assert before[name] == after[name]
    assert [u for u in before["users"] if u["id"] != owner] == [
        u for u in after["users"] if u["id"] != owner
    ]
    assert [s for s in before["auth_sessions"] if s["user_id"] != owner] == [
        s for s in after["auth_sessions"] if s["user_id"] != owner
    ]
    assert (
        client.post(
            "/api/v1/auth/reset-password", json={"token": token, "password": OLD}, headers=headers
        ).status_code
        == 400
    )
    for password, status in [(OLD, 401), (NEW, 200)]:
        assert (
            client.post(
                "/api/v1/auth/login",
                json={"email": "person@example.com", "password": password},
                headers=headers,
            ).status_code
            == status
        )


@pytest.mark.parametrize("case", ["expired", "unknown", "inactive", "revoked"])
def test_invalid_token_cases(client, db, configured, case):
    owner = seed(db)
    token = issue(db, configured)
    record = db.scalar(select(PasswordReset))
    if case == "expired":
        record.expires_at = datetime.now(UTC) - timedelta(seconds=1)
    if case == "unknown":
        token = "z" * 43
    if case == "inactive":
        db.get(User, owner).is_active = False
    if case == "revoked":
        record.status = "revoked"
    db.commit()
    original = db.get(User, owner).password_hash
    result = client.post(
        "/api/v1/auth/reset-password",
        json={"token": token, "password": NEW},
        headers={"Origin": configured.frontend_origin},
    )
    assert result.status_code == 400
    assert "invalid, expired, or already used" in result.json()["detail"]
    db.expire_all()
    assert db.get(User, owner).password_hash == original


@pytest.mark.parametrize(
    "payload",
    [
        {"token": "private-token", "password": NEW},
        {"token": "a" * 43, "password": "short"},
        {"token": "a" * 43, "password": "x" * 129},
    ],
)
def test_validation_never_echoes_inputs(client, configured, payload):
    response = client.post(
        "/api/v1/auth/reset-password", json=payload, headers={"Origin": configured.frontend_origin}
    )
    assert response.status_code == 422
    assert payload["password"] not in response.text and payload["token"] not in response.text


def test_inactive_request_creates_no_delivery(db, configured):
    owner = seed(db)
    db.get(User, owner).is_active = False
    db.commit()
    request_reset(db, "person@example.com", configured)
    db.commit()
    assert db.scalar(select(PasswordReset)) is None


def test_missing_config_same_failure_for_every_account(client, db, configured, monkeypatch):
    seed(db)
    monkeypatch.setenv("RESEND_API_KEY", "")
    get_settings.cache_clear()
    results = [
        client.post(
            "/api/v1/auth/forgot-password",
            json={"email": email},
            headers={"Origin": configured.frontend_origin},
        )
        for email in ["person@example.com", "unknown@example.com"]
    ]
    assert results[0].status_code == results[1].status_code == 503
    assert results[0].json() == results[1].json()
    assert db.scalar(select(PasswordReset)) is None


def test_delivery_failures_are_bounded_and_safe(db, configured, caplog):
    seed(db)
    request_reset(db, "person@example.com", configured)
    db.commit()

    def fail(*args):
        raise email_delivery.EmailUnavailable("sensitive provider response")

    for attempt in range(3):
        assert deliver_one(db, configured, fail) == "delivery_failed"
        db.commit()
        row = db.scalar(select(PasswordReset))
        assert row.token_hash is None and row.last_error == "email_delivery_failed"
        assert row.status == ("failed" if attempt == 2 else "pending")
        row.next_attempt_at = datetime.now(UTC) - timedelta(seconds=1)
        db.commit()
    assert "sensitive" not in caplog.text
    assert deliver_one(db, configured, fail) == "idle"


def test_rollback_restores_password_token_and_sessions(db, configured, monkeypatch):
    seed(db)
    token = issue(db, configured)
    before = snapshot(db)
    execute = db.execute

    def fail(statement, *args, **kwargs):
        if getattr(statement, "is_update", False) and statement.table.name == "auth_sessions":
            raise RuntimeError("synthetic database failure")
        return execute(statement, *args, **kwargs)

    monkeypatch.setattr(db, "execute", fail)
    with pytest.raises(RuntimeError):
        complete_reset(db, token, NEW)
    db.rollback()
    assert snapshot(db) == before


def test_request_rollback_keeps_previous_link(db, configured):
    seed(db)
    token = issue(db, configured)
    request_reset(db, "person@example.com", configured)
    db.rollback()
    complete_reset(db, token, NEW)
    db.rollback()


def test_origin_and_shared_rate_limits(client, db, configured):
    payload = {"email": "unknown@example.com"}
    assert client.post("/api/v1/auth/forgot-password", json=payload).status_code == 403
    for _ in range(3):
        assert (
            client.post(
                "/api/v1/auth/forgot-password",
                json=payload,
                headers={"Origin": configured.frontend_origin},
            ).status_code
            == 202
        )
    result = client.post(
        "/api/v1/auth/forgot-password", json=payload, headers={"Origin": configured.frontend_origin}
    )
    assert result.status_code == 429 and "Retry-After" in result.headers
    assert "unknown@example.com" not in repr(snapshot(db)["password_reset_rate_buckets"])
    assert not rate_allowed(db, configured, "reset-email", "unknown@example.com", 3, 3600)
    assert db.scalar(select(ResetRateBucket)) is not None


def test_development_reset_revokes_email_tokens(db, configured):
    from app.dev_reset_password import reset_password

    seed(db)
    token = issue(db, configured)
    reset_password(db, configured, "person@example.com", NEW)
    db.commit()
    with pytest.raises(InvalidReset):
        complete_reset(db, token, OLD)
    db.rollback()


def test_resend_adapter_template_and_failures(configured, monkeypatch, caplog):
    captured = []

    class Response:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def read(self, size):
            return b'{"id":"synthetic-message-id"}'

    def open_request(request, timeout):
        captured.append(request)
        return Response()

    monkeypatch.setattr(
        email_delivery, "build_opener", lambda *a: SimpleNamespace(open=open_request)
    )
    email_delivery.send_reset_email(configured, "person@example.com", "a" * 43)
    import json

    request = captured[0]
    body = json.loads(request.data)
    assert request.full_url == "https://api.resend.com/emails"
    assert "#token=" + "a" * 43 in body["text"]
    assert "DocuMind AI" in body["html"]
    assert "ignore this email" in body["text"]
    Response.status = 503
    with pytest.raises(email_delivery.EmailUnavailable):
        email_delivery.send_reset_email(configured, "person@example.com", "secret")
    assert "secret" not in caplog.text


@pytest.mark.parametrize(
    "url",
    [
        "https://attacker.example/reset-password",
        "http://127.0.0.1:5173/reset-password?token=x",
        "http://127.0.0.1:5173/reset-password#x",
        "http://127.0.0.1:5173/other",
    ],
)
def test_untrusted_reset_urls_rejected(configured, url):
    with pytest.raises(email_delivery.EmailUnavailable):
        email_delivery.validate_email_config(
            configured.model_copy(update={"password_reset_url": url})
        )


def test_production_requires_https(configured):
    with pytest.raises(email_delivery.EmailUnavailable):
        email_delivery.validate_email_config(
            configured.model_copy(update={"app_env": "production"})
        )


@pytest.mark.parametrize("case", ["expired", "inactive"])
def test_worker_does_not_send_ineligible_requests(db, configured, case):
    owner = seed(db)
    request_reset(db, "person@example.com", configured)
    db.commit()
    if case == "expired":
        db.scalar(select(PasswordReset)).expires_at = datetime.now(UTC) - timedelta(seconds=1)
    else:
        db.get(User, owner).is_active = False
    db.commit()
    sent = []
    assert deliver_one(db, configured, lambda *args: sent.append(args)) == "expired"
    db.commit()
    assert sent == []
    assert db.scalar(select(PasswordReset)).status == "revoked"


def test_failed_delivery_can_retry_successfully(db, configured):
    seed(db)
    request_reset(db, "person@example.com", configured)
    db.commit()

    def fail(*args):
        raise email_delivery.EmailUnavailable

    assert deliver_one(db, configured, fail) == "delivery_failed"
    db.commit()
    record = db.scalar(select(PasswordReset))
    record.next_attempt_at = datetime.now(UTC) - timedelta(seconds=1)
    db.commit()
    sent = []
    assert deliver_one(db, configured, lambda s, e, t: sent.append(t)) == "accepted"
    db.commit()
    complete_reset(db, sent[0], NEW)
    db.commit()


def test_api_database_failure_is_safe(client, db, configured, monkeypatch, caplog):
    from sqlalchemy.exc import SQLAlchemyError

    from app.api.v1.routes import password_reset as routes

    seed(db)

    def fail(*args):
        raise SQLAlchemyError("private database data")

    monkeypatch.setattr(routes, "request_reset", fail)
    result = client.post(
        "/api/v1/auth/forgot-password",
        json={"email": "person@example.com"},
        headers={"Origin": configured.frontend_origin},
    )
    assert result.status_code == 503
    assert "private database data" not in result.text + caplog.text
    assert db.scalar(select(PasswordReset)) is None
