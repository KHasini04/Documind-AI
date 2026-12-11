from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models import AuthSession, User  # noqa: F401

TEST_SECRET = "synthetic-test-signing-secret-never-use-in-production-12345"


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch, tmp_path) -> Generator[TestClient, None, None]:
    monkeypatch.setenv("AUTH_SECRET_KEY", TEST_SECRET)
    monkeypatch.setenv("CHROMA_STORAGE_DIR", str(tmp_path / "chroma"))
    from app.core.config import get_settings
    from app.core.rate_limit import auth_rate_limiter

    get_settings.cache_clear()
    auth_rate_limiter.clear()
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    from app.modules.documents import processing

    monkeypatch.setattr(processing, "SessionLocal", test_session)

    def override_get_db() -> Generator[Session, None, None]:
        db = test_session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)
    engine.dispose()
    get_settings.cache_clear()


@pytest.fixture
def origin() -> dict[str, str]:
    from app.core.config import get_settings

    return {"Origin": get_settings().frontend_origin}


@pytest.fixture
def test_secret() -> str:
    return TEST_SECRET


@pytest.fixture
def db_session(client: TestClient) -> Generator[Session, None, None]:
    get_db_override = app.dependency_overrides.get(get_db)
    if get_db_override is not None:
        session_gen = get_db_override()
        session = next(session_gen)
        try:
            yield session
        finally:
            session.close()
    else:
        from app.db.session import SessionLocal

        session = SessionLocal()
        try:
            yield session
        finally:
            session.close()

