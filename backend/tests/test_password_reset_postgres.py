"""Opt in with RESET_TEST_POSTGRES=1; only a newly created random schema is mutated."""

import importlib.util
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from uuid import uuid4

import pytest
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from alembic.operations import Operations
from fastapi import HTTPException, Response
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.schema import CreateSchema, DropSchema
from starlette.requests import Request
from test_dev_reset_password import NEW, OLD, seed

from app.api.v1.routes.auth import login, refresh
from app.core.config import Settings, get_settings
from app.core.security import issue_session, password_hash
from app.db.base import Base
from app.models import AuthSession, PasswordReset, User
from app.modules.password_reset import (
    InvalidReset,
    complete_reset,
    deliver_one,
    rate_allowed,
    request_reset,
)
from app.schemas.auth import LoginRequest

pytestmark = pytest.mark.skipif(
    os.environ.get("RESET_TEST_POSTGRES") != "1",
    reason="Opt-in isolated PostgreSQL schema: RESET_TEST_POSTGRES=1",
)
SETTINGS = Settings(
    _env_file=None,
    app_env="development",
    auth_secret_key="synthetic-postgres-test-key-only-1234567890",
)


@pytest.fixture
def pg():
    schema = "test_password_reset_" + uuid4().hex
    assert schema.startswith("test_password_reset_") and len(schema) == 52
    admin = create_engine(str(get_settings().database_url), hide_parameters=True)
    engine = None
    created = False
    try:
        with admin.begin() as conn:
            conn.execute(CreateSchema(schema))
            created = True
        engine = create_engine(
            str(get_settings().database_url),
            hide_parameters=True,
            connect_args={
                "options": f"-csearch_path={schema} -clock_timeout=10000 -cstatement_timeout=20000"
            },
        )
        with engine.begin() as conn:
            assert conn.exec_driver_sql("SELECT current_schema()").scalar() == schema
            context = MigrationContext.configure(conn)
            with Operations.context(context):
                for path in sorted(
                    (Path(__file__).parents[1] / "migrations" / "versions").glob("*.py")
                ):
                    spec = importlib.util.spec_from_file_location(path.stem, path)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    module.upgrade()
        yield engine
    finally:
        if engine is not None:
            engine.dispose()
        if created:
            # Drop only the exact random schema this fixture created, never public.
            with admin.begin() as conn:
                conn.execute(DropSchema(schema, cascade=True))
        admin.dispose()


def prepare(engine):
    tokens = []
    with Session(engine) as db:
        owner = seed(db)
        request_reset(db, "person@example.com", SETTINGS)
        db.commit()
        deliver_one(db, SETTINGS, lambda s, e, t: tokens.append(t))
        db.commit()
    return owner, tokens[0]


def race(*functions):
    barrier = Barrier(len(functions))

    def start(fn):
        barrier.wait(timeout=10)
        return fn()

    with ThreadPoolExecutor(max_workers=len(functions)) as pool:
        futures = [pool.submit(start, fn) for fn in functions]
        return [future.result(timeout=30) for future in futures]


def test_postgres_migrations_match_models(pg):
    with pg.connect() as conn:
        assert compare_metadata(MigrationContext.configure(conn), Base.metadata) == []


def test_postgres_concurrent_reset_single_winner(pg):
    owner, token = prepare(pg)

    def reset():
        try:
            with Session(pg) as db, db.begin():
                complete_reset(db, token, NEW)
            return "ok"
        except InvalidReset:
            return "invalid"

    assert sorted(race(reset, reset)) == ["invalid", "ok"]
    with Session(pg) as db:
        assert password_hash.verify(NEW, db.get(User, owner).password_hash)
        assert all(
            s.revoked_at
            for s in db.scalars(select(AuthSession).where(AuthSession.user_id == owner))
        )


def test_postgres_concurrent_requests_revoke_predecessors(pg):
    owner, token = prepare(pg)

    def request():
        with Session(pg) as db, db.begin():
            request_reset(db, "person@example.com", SETTINGS)

    race(request, request)
    with Session(pg) as db:
        assert (
            len(list(db.scalars(select(PasswordReset).where(PasswordReset.status == "pending"))))
            == 1
        )
        with pytest.raises(InvalidReset):
            complete_reset(db, token, NEW)


@pytest.mark.parametrize("operation", ["login", "refresh"])
def test_postgres_reset_serializes_with_authentication(pg, operation):
    owner, token = prepare(pg)
    with Session(pg) as db:
        raw_refresh, _, _, _ = issue_session(db, db.get(User, owner), SETTINGS)
        db.commit()
    request = Request(
        {
            "type": "http",
            "headers": [
                (b"origin", SETTINGS.frontend_origin.encode()),
                (b"cookie", f"{SETTINGS.auth_cookie_name}={raw_refresh}".encode()),
            ],
        }
    )

    def reset():
        with Session(pg) as db, db.begin():
            complete_reset(db, token, NEW)

    def authenticate():
        with Session(pg) as db:
            try:
                if operation == "login":
                    login(
                        LoginRequest(email="person@example.com", password=OLD),
                        request,
                        Response(),
                        db,
                        SETTINGS,
                    )
                else:
                    refresh(request, Response(), db, SETTINGS)
            except HTTPException as error:
                assert error.status_code == 401

    race(reset, authenticate)
    with Session(pg) as db:
        assert all(
            s.revoked_at
            for s in db.scalars(select(AuthSession).where(AuthSession.user_id == owner))
        )


def test_postgres_delivery_claim_is_exclusive(pg):
    with Session(pg) as db:
        seed(db)
        request_reset(db, "person@example.com", SETTINGS)
        db.commit()
    sent = []

    def worker():
        with Session(pg) as db, db.begin():
            return deliver_one(db, SETTINGS, lambda s, e, t: sent.append(t))

    assert sorted(race(worker, worker)) == ["accepted", "idle"]
    assert len(sent) == 1


def test_postgres_rollback_keeps_token_usable(pg):
    owner, token = prepare(pg)
    with Session(pg) as db:
        complete_reset(db, token, NEW)
        db.rollback()
        assert password_hash.verify(OLD, db.get(User, owner).password_hash)
        complete_reset(db, token, NEW)
        db.commit()


def test_postgres_shared_rate_limit_is_atomic(pg):
    def consume():
        with Session(pg) as db, db.begin():
            return rate_allowed(db, SETTINGS, "test", "same-client", 3, 3600)

    assert sum(race(*([consume] * 6))) == 3
