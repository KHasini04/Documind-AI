from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import select

from app import dev_reset_password as recovery
from app.core.config import Settings
from app.core.security import password_hash
from app.db.base import Base
from app.db.session import get_db
from app.models import (
    ActivityEvent,
    AuthSession,
    Document,
    DocumentChunk,
    DocumentChunkSource,
    DocumentIndexingJob,
    DocumentSegment,
    User,
)

OLD = "synthetic-old-password-only-for-tests"
NEW = "synthetic-new-password-only-for-tests"
DEV = Settings(_env_file=None, app_env="development")


@pytest.fixture
def db(client):
    generator = client.app.dependency_overrides[get_db]()
    session = next(generator)
    yield session
    generator.close()


def snapshot(db):
    return {
        table.name: [dict(row) for row in db.execute(select(table)).mappings()]
        for table in Base.metadata.sorted_tables
    }


def seed(db):
    user = User(
        email="person@example.com", full_name="Existing", password_hash=password_hash.hash(OLD)
    )
    other = User(
        email="other@example.com", full_name="Other", password_hash=password_hash.hash(OLD)
    )
    db.add_all([user, other])
    db.flush()
    doc = Document(
        user_id=user.id,
        original_filename="kept.txt",
        storage_key="kept",
        file_extension=".txt",
        mime_type="text/plain",
        file_size_bytes=12,
    )
    db.add(doc)
    db.flush()
    segment = DocumentSegment(
        document_id=doc.id, ordinal=0, text="Preserve text", source_kind="paragraph", source_index=1
    )
    chunk = DocumentChunk(
        id="a" * 64, document_id=doc.id, pipeline_version="v1", ordinal=0, text="Preserve text"
    )
    db.add_all([segment, chunk])
    db.flush()
    db.add_all(
        [
            DocumentChunkSource(
                chunk_id=chunk.id,
                document_id=doc.id,
                source_segment_id=segment.id,
                ordinal=0,
                source_kind="paragraph",
                source_index=1,
            ),
            DocumentIndexingJob(document_id=doc.id, pipeline_version="v1"),
            ActivityEvent(
                user_id=user.id,
                document_id=doc.id,
                document_name="kept.txt",
                event_type="document_uploaded",
            ),
        ]
    )
    from uuid import uuid4

    for index, owner in enumerate([user, user, user, other]):
        db.add(
            AuthSession(
                user_id=owner.id,
                family_id=uuid4(),
                refresh_token_hash=str(index) * 64,
                expires_at=datetime.now(UTC) + timedelta(days=1),
                revoked_at=datetime.now(UTC) if index == 2 else None,
            )
        )
    db.commit()
    return user.id


def test_reset_preserves_all_content_and_other_users(db):
    user_id = seed(db)
    before = snapshot(db)
    recovery.reset_password(db, DEV, "PERSON@EXAMPLE.COM", NEW)
    db.commit()
    after = snapshot(db)
    for name in before:
        if name not in {"users", "auth_sessions"}:
            assert after[name] == before[name]
    for old, new in zip(before["users"], after["users"], strict=True):
        if old["id"] == user_id:
            assert new["password_hash"].startswith("$argon2id$")
            assert password_hash.verify(NEW, new["password_hash"])
            assert not password_hash.verify(OLD, new["password_hash"])
            new["password_hash"] = old["password_hash"]
        assert old == new
    for old, new in zip(before["auth_sessions"], after["auth_sessions"], strict=True):
        if old["user_id"] == user_id and old["revoked_at"] is None:
            assert new["revoked_at"] is not None
            new["revoked_at"] = None
        assert old == new


def test_reset_rejects_old_login_refresh_and_access_but_accepts_new(client, origin, db):
    seed(db)

    def login(password):
        return client.post(
            "/api/v1/auth/login",
            headers=origin,
            json={"email": "person@example.com", "password": password},
        )

    initial = login(OLD)
    assert initial.status_code == 200
    recovery.reset_password(db, DEV, "person@example.com", NEW)
    db.commit()
    assert client.post("/api/v1/auth/refresh", headers=origin).status_code == 401
    assert (
        client.get(
            "/api/v1/auth/me", headers={"Authorization": "Bearer " + initial.json()["access_token"]}
        ).status_code
        == 401
    )
    assert login(OLD).status_code == 401
    assert login(NEW).status_code == 200


@pytest.mark.parametrize("case", ["unknown", "inactive", "short", "long", "invalid_email"])
def test_invalid_reset_makes_no_changes(db, case):
    user_id = seed(db)
    if case == "inactive":
        db.get(User, user_id).is_active = False
        db.commit()
    before = snapshot(db)
    email = {"unknown": "unknown@example.com", "invalid_email": "invalid"}.get(
        case, "person@example.com"
    )
    password = {"short": "short", "long": "x" * 129}.get(case, NEW)
    with pytest.raises(recovery.ResetError):
        recovery.reset_password(db, DEV, email, password)
    db.rollback()
    assert snapshot(db) == before


@pytest.mark.parametrize("mode", ["production", "prod", "staging", "test", ""])
def test_non_development_rejected_before_database_access(mode):
    with pytest.raises(recovery.ResetError, match="APP_ENV"):
        recovery.reset_password(
            None, Settings(_env_file=None, app_env=mode), "person@example.com", NEW
        )


def test_default_development_is_not_explicit(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)
    with pytest.raises(recovery.ResetError):
        recovery.require_development(Settings(_env_file=None))


def test_failure_after_hash_update_rolls_back(db, monkeypatch):
    seed(db)
    before = snapshot(db)
    execute = db.execute

    def fail_revocation(statement, *args, **kwargs):
        if getattr(statement, "is_update", False) and statement.table.name == "auth_sessions":
            raise RuntimeError("synthetic failure")
        return execute(statement, *args, **kwargs)

    monkeypatch.setattr(db, "execute", fail_revocation)
    with pytest.raises(RuntimeError):
        recovery.reset_password(db, DEV, "person@example.com", NEW)
    db.rollback()
    assert snapshot(db) == before


@pytest.fixture
def cli(monkeypatch):
    monkeypatch.setattr(recovery.sys, "argv", ["dev_reset_password"])
    monkeypatch.setattr(recovery, "get_settings", lambda: DEV)
    monkeypatch.setattr(recovery.sys.stdin, "isatty", lambda: True)
    inputs = iter(["yes", "person@example.com"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr(recovery.getpass, "getpass", lambda _: NEW)


def test_cli_commits_reset(db, monkeypatch, cli, capsys):
    user_id = seed(db)
    engine = db.get_bind()
    monkeypatch.setattr(engine, "dispose", lambda: None)
    monkeypatch.setattr(recovery, "create_engine", lambda *a, **k: engine)
    assert recovery.main() == 0
    db.expire_all()
    assert password_hash.verify(NEW, db.get(User, user_id).password_hash)
    assert all(
        s.revoked_at for s in db.scalars(select(AuthSession).where(AuthSession.user_id == user_id))
    )
    output = capsys.readouterr()
    assert NEW not in output.out + output.err
    assert "Password reset completed" in output.out


@pytest.mark.parametrize("failure", ["production", "pipe", "mismatch", "getpass", "database"])
def test_cli_fails_safely(cli, monkeypatch, capsys, failure):
    if failure == "production":
        monkeypatch.setattr(
            recovery, "get_settings", lambda: Settings(_env_file=None, app_env="production")
        )
    elif failure == "pipe":
        monkeypatch.setattr(recovery.sys.stdin, "isatty", lambda: False)
    elif failure == "mismatch":
        passwords = iter([NEW, OLD])
        monkeypatch.setattr(recovery.getpass, "getpass", lambda _: next(passwords))
    elif failure == "getpass":

        def insecure(_):
            import warnings

            warnings.warn("cannot hide input", recovery.getpass.GetPassWarning, stacklevel=2)

        monkeypatch.setattr(recovery.getpass, "getpass", insecure)
    calls = []

    def fail_engine(*args, **kwargs):
        calls.append(True)
        assert kwargs["hide_parameters"] and not kwargs["echo"]
        raise RuntimeError("sensitive-database-secret")

    monkeypatch.setattr(recovery, "create_engine", fail_engine)
    assert recovery.main() == 1
    assert bool(calls) == (failure == "database")
    output = capsys.readouterr()
    assert "sensitive-database-secret" not in output.out + output.err
    assert NEW not in output.out + output.err
