import os
from dataclasses import replace
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from test_rag_orchestration import create_claim, create_document

from app.core.config import Settings
from app.db.base import Base
from app.models import DocumentChunk
from app.modules.rag.chroma_store import ChromaVectorStore
from app.modules.rag.dense_retrieval import RetrievalError, retrieve_dense
from app.modules.rag.orchestration import index_claimed_job
from app.modules.rag.vector_store import VectorRecord, VectorSearchResult, VectorSource


class Provider:
    def __init__(self):
        self.calls = []
        self.vector = [1.0] + [0.0] * 127

    def embed_query(self, text):
        self.calls.append(text)
        return self.vector


class Store:
    def __init__(self, candidates):
        self.candidates = candidates
        self.calls = []
        self.hook = lambda: None
        self.initialized = False

    def initialize(self):
        self.initialized = True

    def search(self, vector, **kwargs):
        assert self.initialized
        self.calls.append((vector, kwargs))
        self.hook()
        return self.candidates[: kwargs["limit"]]


def seed(db):
    doc = create_document(
        db, segments=[("solar energy", "pdf_page", 1, 1), ("wind energy", "paragraph", 2, None)]
    )
    _, claim = create_claim(db, doc)
    assert index_claimed_job(db, claim).status == "indexed"
    db.commit()
    chunks = db.scalars(
        select(DocumentChunk)
        .where(DocumentChunk.document_id == doc.id)
        .order_by(DocumentChunk.ordinal)
    ).all()
    candidates = [
        VectorSearchResult(c.id, doc.id, doc.user_id, c.pipeline_version, c.text, distance, ())
        for c, distance in zip(reversed(chunks), [0.1, 0.4], strict=True)
    ]
    return doc, chunks, Provider(), Store(candidates)


@pytest.fixture
def setup():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        yield (db, *seed(db))
    engine.dispose()


def run(setup, **overrides):
    db, doc, _, provider, store = setup
    args = dict(
        owner_id=doc.user_id,
        document_id=doc.id,
        provider=provider,
        store=store,
        settings=Settings(_env_file=None, embedding_dimensions=128),
    )
    args.update(overrides)
    query = args.pop("query", "renewable energy")
    return retrieve_dense(db, query, **args)


def test_rank_provenance_and_top_k(setup):
    _, doc, chunks, provider, store = setup
    results = run(setup)
    assert [r.chunk_id for r in results] == [c.id for c in reversed(chunks)]
    assert [r.distance for r in results] == [0.1, 0.4]
    assert [r.ordinal for r in results] == [1, 0]
    assert all(
        r.score_kind == "cosine_distance" and r.pipeline_version == "chunk-v1" for r in results
    )
    assert results[0].sources == (
        VectorSource(chunks[1].sources[0].source_segment_id, "paragraph", 2, None),
    )
    assert results[1].sources[0].page_number == 1
    assert provider.calls == ["renewable energy"]
    assert store.calls[0][1] == dict(
        owner_id=doc.user_id, document_id=doc.id, pipeline_version="chunk-v1", limit=10
    )
    assert run(setup, top_k=1) == results[:1]


@pytest.mark.parametrize("query", ["", "  ", None, 123, "a" * 8001, "\ud800"])
def test_invalid_query(setup, query):
    with pytest.raises(RetrievalError, match="invalid_query"):
        run(setup, query=query)
    assert not setup[3].calls


@pytest.mark.parametrize("top_k", [0, -1, 101, True, 1.5, "2", None])
def test_invalid_limit(setup, top_k):
    with pytest.raises(RetrievalError, match="invalid_top_k"):
        run(setup, top_k=top_k)


def test_unauthorized_and_deleted_document_avoid_external_calls(setup):
    db, doc, _, provider, store = setup
    assert run(setup, owner_id=uuid4()) == []
    assert run(setup, document_id=uuid4()) == []
    db.delete(doc)
    db.commit()
    assert run(setup) == []
    assert not provider.calls and not store.calls


@pytest.mark.parametrize(
    "field,value",
    [
        ("owner_id", uuid4()),
        ("document_id", uuid4()),
        ("pipeline_version", "old"),
        ("text", "stale text"),
        ("chunk_id", "f" * 64),
    ],
)
def test_stale_candidate_discarded(setup, field, value):
    store = setup[4]
    store.candidates = [replace(store.candidates[0], **{field: value})]
    assert run(setup) == []


def test_forged_metadata_cannot_authorize_foreign_chunk(setup):
    db, doc, _, _, store = setup
    other, chunks, _, _ = seed(db)
    store.candidates = [
        VectorSearchResult(chunks[0].id, doc.id, doc.user_id, "chunk-v1", chunks[0].text, 0.0, ())
    ]
    assert other.user_id != doc.user_id
    assert run(setup) == []


def test_same_owner_other_document_is_excluded(setup):
    db, doc, _, _, store = setup
    other, chunks, _, _ = seed(db)
    other.user_id = doc.user_id
    db.commit()
    store.candidates = [
        VectorSearchResult(chunks[0].id, doc.id, doc.user_id, "chunk-v1", chunks[0].text, 0.0, ())
    ]
    assert run(setup) == []


@pytest.mark.parametrize(
    "vector",
    [[], [1.0] * 127, [float("nan")] * 128, [float("inf")] * 128, [True] * 128, [0.0] * 128],
)
def test_embedding_validation(setup, vector):
    setup[3].vector = vector
    with pytest.raises(RetrievalError, match="invalid_embedding_response"):
        run(setup)
    assert not setup[4].calls


@pytest.mark.parametrize("stage", ["embedding", "initialize", "search"])
def test_safe_provider_failures(setup, stage):
    def fail(*args, **kwargs):
        raise RuntimeError("SECRET query API key")

    if stage == "embedding":
        setup[3].embed_query = fail
    else:
        setattr(setup[4], stage, fail)
    with pytest.raises(RetrievalError) as error:
        run(setup)
    assert "SECRET" not in str(error.value)
    assert error.value.code == (
        "embedding_failed" if stage == "embedding" else "vector_search_failed"
    )


def test_empty_and_missing_chunks(setup):
    db, _, chunks, _, store = setup
    db.delete(chunks[1])
    db.commit()
    assert [r.chunk_id for r in run(setup)] == [chunks[0].id]
    store.candidates = []
    assert run(setup) == []


def test_deletion_during_search_rechecked(setup):
    db, doc, _, _, store = setup

    def remove():
        db.delete(doc)
        db.commit()

    store.hook = remove
    assert run(setup) == []


def test_vector_provenance_never_overrides_database(setup):
    store = setup[4]
    store.candidates[0] = replace(
        store.candidates[0], sources=(VectorSource(uuid4(), "fake", 99, 99),)
    )
    assert run(setup)[0].sources[0].page_number is None


def test_real_chroma_dimension_and_model_compatibility(setup, tmp_path):
    _, doc, chunks, provider, _ = setup
    config = Settings(_env_file=None, embedding_dimensions=128, chroma_storage_dir=tmp_path)
    store = ChromaVectorStore(config)
    c = chunks[0]
    store.upsert(
        [
            VectorRecord(
                c.id,
                doc.id,
                doc.user_id,
                c.pipeline_version,
                c.text,
                provider.vector,
                [VectorSource(c.sources[0].source_segment_id, "pdf_page", 1, 1)],
            )
        ]
    )
    result = run(setup, store=store, settings=config)
    assert result[0].distance == pytest.approx(0.0, abs=1e-6)
    for changes in ({"embedding_model": "different"}, {"embedding_dimensions": 256}):
        bad = config.model_copy(update=changes)
        provider.vector = [1.0] + [0.0] * (bad.embedding_dimensions - 1)
        with pytest.raises(RetrievalError, match="vector_search_failed"):
            run(setup, store=ChromaVectorStore(bad), settings=bad)


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="Requires isolated PostgreSQL via TEST_POSTGRES_URL",
)
def test_postgresql_rechecks_concurrent_deletion():
    engine = create_engine(os.environ["TEST_POSTGRES_URL"])
    owner_id = None
    try:
        with Session(engine) as db:
            setup = (db, *seed(db))
            doc = setup[1]
            owner_id, doc_id = doc.user_id, doc.id

            def remove():
                from app.models import Document

                with Session(engine) as other:
                    other.delete(other.get(Document, doc_id))
                    other.commit()

            setup[4].hook = remove
            assert run(setup) == []
    finally:
        if owner_id is not None:
            from app.models import User

            with Session(engine) as cleanup:
                owner = cleanup.get(User, owner_id)
                if owner:
                    cleanup.delete(owner)
                    cleanup.commit()
        engine.dispose()
