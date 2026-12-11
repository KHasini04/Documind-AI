import os
from dataclasses import replace
from types import SimpleNamespace
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from test_rag_orchestration import create_claim, create_document

from app.core.config import Settings
from app.models import Document, DocumentChunk, DocumentIndexingJob
from app.modules.documents import processing
from app.modules.rag.dense_indexing import index_dense_job
from app.modules.rag.indexing_jobs import claim_next_job, retry_failed_job
from app.modules.rag.orchestration import index_claimed_job
from app.modules.rag.vector_store import VectorStoreError


class FakeEmbedding:
    def __init__(self):
        self.calls = []

    def embed_documents(self, texts):
        self.calls.append(list(texts))
        return [[float(len(text))] + [0.0] * 127 for text in texts]


class FakeStore:
    def __init__(self):
        self.records = {}
        self.calls = 0
        self.fail_at = None

    def upsert(self, records):
        self.calls += 1
        if self.calls == self.fail_at:
            raise RuntimeError("sensitive provider detail")
        self.records.update({r.chunk_id: r for r in records})


@pytest.fixture
def setup(client):
    with processing.SessionLocal() as db:
        document = create_document(
            db,
            segments=[
                ("first page", "pdf_page", 1, 1),
                ("second page", "pdf_page", 2, 2),
                ("third page", "pdf_page", 3, 3),
            ],
        )
        _, chunk_claim = create_claim(db, document)
        assert index_claimed_job(db, chunk_claim).status == "indexed"
        db.add(DocumentIndexingJob(document_id=document.id, pipeline_version="chunk-v1"))
        db.commit()
        claim = claim_next_job(db)
        db.commit()
        yield db, document, claim, FakeEmbedding(), FakeStore()


def run(setup, **kwargs):
    db, document, claim, provider, store = setup
    args = dict(
        owner_id=document.user_id,
        provider=provider,
        store=store,
        settings=Settings(_env_file=None, embedding_dimensions=128, embedding_batch_size=2),
    )
    args.update(kwargs)
    return index_dense_job(db, claim, **args)


def test_success_mapping_and_rollback_retry(setup):
    db, document, claim, provider, store = setup
    assert run(setup).status == "indexed"
    assert [len(c) for c in provider.calls] == [2, 1]
    chunks = db.scalars(select(DocumentChunk).where(DocumentChunk.document_id == document.id)).all()
    assert set(store.records) == {c.id for c in chunks}
    for chunk in chunks:
        record = store.records[chunk.id]
        assert record.owner_id == document.user_id
        assert record.document_id == document.id
        assert record.pipeline_version == claim.pipeline_version
        assert record.text == chunk.text
        assert record.embedding[0] == len(chunk.text)
        assert record.sources[0].segment_id == chunk.sources[0].source_segment_id
        assert record.sources[0].page_number == chunk.sources[0].page_number
    db.rollback()
    assert db.get(DocumentIndexingJob, claim.job_id).status == "processing"
    assert run(setup).status == "indexed"
    db.commit()
    assert len(store.records) == 3
    assert run(setup).status == "stale_claim"


@pytest.mark.parametrize("mode", ["raise", "count", "dimension", "nan", "bool"])
def test_embedding_failures_are_safe(setup, mode):
    class Bad:
        def embed_documents(self, texts):
            if mode == "raise":
                raise RuntimeError("secret document and API key")
            if mode == "count":
                return []
            return [
                [float("nan") if mode == "nan" else True if mode == "bool" else 1.0]
                * (127 if mode == "dimension" else 128)
                for _ in texts
            ]

    result = run(setup, provider=Bad())
    assert result.status == "failed"
    expected = "embedding_failed" if mode == "raise" else "invalid_embedding_response"
    assert result.error_code == expected
    db, _, claim, _, store = setup
    db.commit()
    assert db.get(DocumentIndexingJob, claim.job_id).last_error == expected
    assert not store.records


@pytest.mark.parametrize("fail_at", [1, 2])
def test_partial_write_retry(setup, fail_at):
    db, _, claim, _, store = setup
    store.fail_at = fail_at
    assert run(setup).error_code == "vector_storage_failed"
    db.commit()
    assert len(store.records) == (0 if fail_at == 1 else 2)
    assert retry_failed_job(db, job_id=claim.job_id)
    db.commit()
    retry = claim_next_job(db)
    db.commit()
    assert retry.attempt_count == 2
    store.fail_at = None
    assert run((db, setup[1], retry, setup[3], store)).status == "indexed"
    db.commit()
    assert len(store.records) == 3


def test_owner_and_deleted_document(setup):
    db, document, _, provider, store = setup
    assert run(setup, owner_id=uuid4()).status == "document_missing"
    db.delete(document)
    db.commit()
    assert run(setup).status == "document_missing"
    assert not provider.calls and not store.records


def test_empty_chunks(setup):
    db = setup[0]
    for chunk in db.scalars(select(DocumentChunk)).all():
        db.delete(chunk)
    db.commit()
    assert run(setup).error_code == "empty_persisted_chunks"
    assert not setup[3].calls and not setup[4].records


def test_stale_claim_before_and_during_provider(setup):
    db, doc, claim, provider, store = setup
    assert (
        run((db, doc, replace(claim, claim_token=uuid4()), provider, store)).status == "stale_claim"
    )

    class Steal:
        def embed_documents(self, texts):
            job = db.get(DocumentIndexingJob, claim.job_id)
            job.claim_token = uuid4()
            db.flush()
            return provider.embed_documents(texts)

    assert run(setup, provider=Steal()).status == "stale_claim"
    assert not store.records
    assert db.get(DocumentIndexingJob, claim.job_id).status == "processing"


def test_inactive_owner(setup):
    setup[1].user.is_active = False
    setup[0].commit()
    assert run(setup).error_code == "document_not_ready"
    assert not setup[3].calls


@pytest.mark.parametrize("fails", [False, True])
def test_deletion_cleanup_is_owner_scoped_and_required(setup, monkeypatch, fails):
    from fastapi import HTTPException

    from app.api.v1.routes import documents

    db, doc, _, _, store = setup
    assert run(setup).status == "indexed"
    db.commit()
    document_id, owner_id = doc.id, doc.user_id
    calls = []

    def cleanup(document_id, *, owner_id):
        calls.append((document_id, owner_id))
        if fails:
            raise VectorStoreError("delete_failed")
        store.records.clear()

    monkeypatch.setattr(
        documents, "ChromaVectorStore", lambda _: SimpleNamespace(delete_document=cleanup)
    )
    monkeypatch.setattr(
        documents, "create_document_storage", lambda _: SimpleNamespace(delete=lambda _: None)
    )
    if fails:
        with pytest.raises(HTTPException) as error:
            documents.delete_document(document_id, doc.user, db, Settings(_env_file=None))
        assert error.value.status_code == 503
        db.rollback()
        assert db.get(Document, document_id) is not None
        assert len(store.records) == 3
    else:
        documents.delete_document(document_id, doc.user, db, Settings(_env_file=None))
        assert db.get(Document, document_id) is None
        assert not store.records
    assert calls == [(document_id, owner_id)]


def test_claim_lost_during_storage_cannot_fail_or_complete(setup):
    db, _, claim, _, store = setup

    def steal(records):
        db.get(DocumentIndexingJob, claim.job_id).claim_token = uuid4()
        db.flush()
        raise RuntimeError("private details")

    store.upsert = steal
    assert run(setup).status == "stale_claim"
    job = db.get(DocumentIndexingJob, claim.job_id)
    assert job.status == "processing" and job.last_error is None


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="Requires isolated migrated PostgreSQL via TEST_POSTGRES_URL",
)
def test_postgresql_dense_locks_and_caller_rollback():
    engine = create_engine(os.environ["TEST_POSTGRES_URL"])
    owner_id = None
    try:
        with Session(engine) as db:
            doc = create_document(db, segments=[("postgres page", "pdf_page", 1, 1)])
            owner_id = doc.user_id
            version = "dense-" + uuid4().hex
            _, chunk_claim = create_claim(db, doc, version)
            assert index_claimed_job(db, chunk_claim).status == "indexed"
            db.add(DocumentIndexingJob(document_id=doc.id, pipeline_version=version))
            db.commit()
            claim = claim_next_job(db, pipeline_version=version)
            db.commit()
            store = FakeStore()

            class Probe(FakeEmbedding):
                def embed_documents(self, texts):
                    for model, identifier in [
                        (Document, claim.document_id),
                        (DocumentIndexingJob, claim.job_id),
                    ]:
                        with Session(engine) as other:
                            with pytest.raises(OperationalError):
                                other.scalar(
                                    select(model.id)
                                    .where(model.id == identifier)
                                    .with_for_update(nowait=True)
                                )
                            other.rollback()
                    return super().embed_documents(texts)

            args = dict(
                owner_id=doc.user_id,
                provider=Probe(),
                store=store,
                settings=Settings(_env_file=None, embedding_dimensions=128),
            )
            assert index_dense_job(db, claim, **args).status == "indexed"
            db.rollback()
            assert db.get(DocumentIndexingJob, claim.job_id).status == "processing"
            assert index_dense_job(db, claim, **args).status == "indexed"
            db.commit()
            assert len(store.records) == 1
    finally:
        if owner_id is not None:
            with Session(engine) as cleanup:
                from app.models import User

                saved = cleanup.get(User, owner_id)
                if saved is not None:
                    cleanup.delete(saved)
                    cleanup.commit()
        engine.dispose()
