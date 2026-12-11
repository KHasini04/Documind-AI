import os
from dataclasses import replace
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from test_rag_bm25 import seed

from app.db.base import Base
from app.models import Document, DocumentChunk, User
from app.modules.rag import hybrid_retrieval as hybrid
from app.modules.rag.bm25_retrieval import KeywordChunk
from app.modules.rag.dense_retrieval import RetrievedChunk


def prepare(db, monkeypatch):
    doc = seed(db, ["tax", "tax fee", "payment"])
    chunks = db.scalars(
        select(DocumentChunk)
        .where(DocumentChunk.document_id == doc.id)
        .order_by(DocumentChunk.ordinal)
    ).all()
    dense = [RetrievedChunk(c.id, c.text, 0.2, doc.id, c.ordinal, "chunk-v1", ()) for c in chunks]
    lexical = [KeywordChunk(c.id, c.text, 100, doc.id, c.ordinal, "chunk-v1", ()) for c in chunks]
    state = dict(dense=dense, lexical=lexical, calls=[], hook=lambda: None)

    def dense_call(session, query, **kwargs):
        state["calls"].append(("dense", session, query, kwargs))
        return state["dense"][: kwargs["top_k"]]

    def bm25_call(session, query, **kwargs):
        state["calls"].append(("bm25", session, query, kwargs))
        state["hook"]()
        return state["lexical"][: kwargs["top_k"]]

    monkeypatch.setattr(hybrid, "retrieve_dense", dense_call)
    monkeypatch.setattr(hybrid, "retrieve_bm25", bm25_call)
    return db, doc, chunks, state


@pytest.fixture
def setup(monkeypatch):
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        yield prepare(db, monkeypatch)
    engine.dispose()


def run(setup, **kwargs):
    db, doc, _, _ = setup
    args = dict(owner_id=doc.user_id, document_id=doc.id)
    args.update(kwargs)
    return hybrid.retrieve_hybrid(db, "tax", **args)


def test_exact_rrf_overlap_and_single_method_candidates(setup):
    _, _, chunks, s = setup
    s["dense"] = s["dense"][:2]
    s["lexical"] = [s["lexical"][1], s["lexical"][2]]
    results = run(setup)
    assert [r.chunk_id for r in results] == [chunks[1].id, chunks[0].id, chunks[2].id]
    assert results[0].rrf_score == pytest.approx(1 / 62 + 1 / 61)
    assert (results[0].dense_rank, results[0].bm25_rank) == (2, 1)
    assert results[1].bm25_rank is None and results[2].dense_rank is None
    assert results[0].sources[0].page_number == 2
    assert results[0].sources[0].segment_id == chunks[1].sources[0].source_segment_id


def test_duplicates_keep_first_original_rank(setup):
    s = setup[3]
    s["dense"] = [s["dense"][0], s["dense"][0], s["dense"][1]]
    s["lexical"] = []
    results = run(setup, rrf_constant=0)
    assert len(results) == 2
    assert [r.dense_rank for r in results] == [1, 3]
    assert [r.rrf_score for r in results] == [1, 1 / 3]


@pytest.mark.parametrize(
    "dense_empty,bm25_empty,count", [(True, False, 3), (False, True, 3), (True, True, 0)]
)
def test_empty_lists(setup, dense_empty, bm25_empty, count):
    if dense_empty:
        setup[3]["dense"] = []
    if bm25_empty:
        setup[3]["lexical"] = []
    assert len(run(setup)) == count


def test_limits_filters_ties(setup):
    db, doc, chunks, s = setup
    s["lexical"] = list(reversed(s["lexical"]))
    a = run(setup, dense_limit=1, bm25_limit=2, top_k=1)
    assert a[0].chunk_id == chunks[0].id
    assert run(setup, dense_limit=1, bm25_limit=2, top_k=1) == a
    for method, session, query, args in s["calls"]:
        assert session is db and query == "tax"
        assert args["owner_id"] == doc.user_id and args["document_id"] == doc.id
        assert args["pipeline_version"] == "chunk-v1"
        assert args["top_k"] == (1 if method == "dense" else 2)


def test_authorization_recheck_even_with_fake_methods(setup):
    assert run(setup, owner_id=uuid4()) == []
    assert run(setup, document_id=uuid4()) == []
    assert run(setup, pipeline_version="other") == []
    # Forged scope on a real chunk from another owner's document.
    db, doc, _, s = setup
    other = seed(db, ["secret"])
    foreign = db.scalar(select(DocumentChunk).where(DocumentChunk.document_id == other.id))
    s["dense"] = [replace(s["dense"][0], chunk_id=foreign.id, text=foreign.text)]
    s["lexical"] = []
    assert run(setup) == []


@pytest.mark.parametrize("deleted", ["chunk", "document"])
def test_deletion_between_methods(setup, deleted):
    db, doc, chunks, s = setup

    def remove():
        db.delete(chunks[0] if deleted == "chunk" else doc)
        db.commit()

    s["hook"] = remove
    result = run(setup)
    assert all(r.chunk_id != chunks[0].id for r in result)
    assert len(result) == (2 if deleted == "chunk" else 0)


def test_stale_text_does_not_contribute_rank(setup):
    s = setup[3]
    s["dense"] = [replace(s["dense"][0], text="stale")]
    s["lexical"] = s["lexical"][:1]
    result = run(setup)[0]
    assert result.dense_rank is None and result.bm25_rank == 1
    assert result.rrf_score == pytest.approx(1 / 61)


@pytest.mark.parametrize("method", ["retrieve_dense", "retrieve_bm25"])
def test_fail_closed_safe_errors(setup, monkeypatch, method):
    def fail(*args, **kwargs):
        raise RuntimeError("SECRET API key document")

    monkeypatch.setattr(hybrid, method, fail)
    with pytest.raises(hybrid.HybridRetrievalError) as error:
        run(setup)
    assert "SECRET" not in str(error.value)
    assert error.value.code == (
        "dense_retrieval_failed" if method == "retrieve_dense" else "bm25_retrieval_failed"
    )


@pytest.mark.parametrize(
    "options",
    [
        {"top_k": 0},
        {"dense_limit": True},
        {"bm25_limit": 101},
        {"rrf_constant": -1},
        {"rrf_constant": float("nan")},
    ],
)
def test_invalid_options(setup, options):
    with pytest.raises(hybrid.HybridRetrievalError):
        run(setup, **options)
    assert not setup[3]["calls"]


@pytest.mark.skipif(not os.environ.get("TEST_POSTGRES_URL"), reason="Requires isolated PostgreSQL")
def test_postgresql_deleted_between_methods(monkeypatch):
    engine = create_engine(os.environ["TEST_POSTGRES_URL"])
    owner_id = None
    try:
        with Session(engine) as db:
            setup = prepare(db, monkeypatch)
            doc = setup[1]
            owner_id, doc_id = doc.user_id, doc.id

            def remove():
                with Session(engine) as other:
                    other.delete(other.get(Document, doc_id))
                    other.commit()

            setup[3]["hook"] = remove
            assert run(setup) == []
    finally:
        if owner_id:
            with Session(engine) as db:
                user = db.get(User, owner_id)
                if user:
                    db.delete(user)
                    db.commit()
        engine.dispose()


def test_real_services_with_fake_embeddings_and_vectors():
    from test_rag_dense_retrieval import Provider, Store

    from app.core.config import Settings
    from app.modules.rag.vector_store import VectorSearchResult

    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    try:
        with Session(engine) as db:
            doc = seed(db, ["tax tax", "tax fee", "payment"])
            chunks = db.scalars(
                select(DocumentChunk)
                .where(DocumentChunk.document_id == doc.id)
                .order_by(DocumentChunk.ordinal)
            ).all()
            store = Store(
                [
                    VectorSearchResult(c.id, doc.id, doc.user_id, "chunk-v1", c.text, i / 10, ())
                    for i, c in enumerate(chunks)
                ]
            )
            results = hybrid.retrieve_hybrid(
                db,
                "tax",
                owner_id=doc.user_id,
                document_id=doc.id,
                provider=Provider(),
                store=store,
                settings=Settings(_env_file=None, embedding_dimensions=128),
            )
            assert len(results) == 3
            assert results[0].rrf_score == pytest.approx(2 / 61)
            assert results[0].dense_rank == results[0].bm25_rank == 1
            assert results[2].bm25_rank is None
    finally:
        engine.dispose()
