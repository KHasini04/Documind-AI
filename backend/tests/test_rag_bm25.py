import math
import os
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from test_rag_orchestration import create_claim, create_document

from app.db.base import Base
from app.models import DocumentChunk, User
from app.modules.rag.bm25_retrieval import BM25Config, BM25Error, retrieve_bm25, tokenize
from app.modules.rag.orchestration import index_claimed_job


@pytest.fixture
def db():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


def seed(db, texts):
    doc = create_document(
        db, segments=[(text, "pdf_page", n + 1, n + 1) for n, text in enumerate(texts)]
    )
    _, claim = create_claim(db, doc)
    index_claimed_job(db, claim)
    db.commit()
    return doc


def search(db, doc, query, **kwargs):
    return retrieve_bm25(db, query, owner_id=doc.user_id, document_id=doc.id, **kwargs)


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Invoice, PAYMENT! tax", ["invoice", "payment", "tax"]),
        ("తెలుగు పత్రం చెల్లింపు", ["తెలుగు", "పత్రం", "చెల్లింపు"]),
        ("हिंदी भुगतान दस्तावेज़", ["हिंदी", "भुगतान", "दस्तावेज़"]),
        ("Invoice చెల్లింపు भुगतान", ["invoice", "చెల్లింపు", "भुगतान"]),
        ("17/11/2026 REF-AB123", ["17", "11", "2026", "ref", "ab123"]),
        ("१२३ ౧౨౩", ["123", "123"]),
        ("cafe\u0301 CAFÉ", ["café", "café"]),
        ("క్\u200dష క్ష", ["క్ష", "క్ష"]),
        ("\u0301...!", []),
    ],
)
def test_tokenization(text, expected):
    assert tokenize(text) == expected


def test_exact_terms_frequency_and_formula(db):
    doc = seed(db, ["tax tax", "tax fee", "unrelated fee"])
    result = search(db, doc, "tax")
    assert [r.ordinal for r in result] == [0, 1]
    idf = math.log1p(1.5 / 2.5)
    assert result[0].score == pytest.approx(idf * 2 * 2.2 / 3.2)
    assert result[1].score == pytest.approx(idf)
    assert all(r.score_kind == "bm25" for r in result)
    assert search(db, doc, "tax tax") == result
    assert search(db, doc, "taxation") == []


def test_length_normalization_and_config(db):
    doc = seed(db, ["tax", "tax fee cost other words"])
    assert [r.ordinal for r in search(db, doc, "tax")] == [0, 1]
    results = search(db, doc, "tax", config=BM25Config(b=0))
    assert results[0].score == results[1].score


def test_ties_top_k_and_provenance(db):
    doc = seed(db, ["tax", "tax", "tax"])
    first = search(db, doc, "tax", top_k=2)
    assert first == search(db, doc, "tax", top_k=2)
    assert [r.ordinal for r in first] == [0, 1]
    assert first[0].text == "tax" and first[0].pipeline_version == "chunk-v1"
    assert first[0].document_id == doc.id
    assert first[0].sources[0].page_number == 1
    assert first[0].sources[0].source_kind == "pdf_page"


@pytest.mark.parametrize(
    "query,ordinal",
    [("చెల్లింపు", 0), ("भुगतान", 1), ("Invoice చెల్లింపు", 0), ("AB123", 2), ("17/11/2026", 2)],
)
def test_multilingual_and_references(db, query, ordinal):
    doc = seed(db, ["Invoice చెల్లింపు", "भुगतान दस्तावेज़", "REF-AB123 17/11/2026"])
    assert search(db, doc, query)[0].ordinal == ordinal


@pytest.mark.parametrize("query", ["", "   ", "?!", "absent"])
def test_empty_or_zero_match(db, query):
    doc = seed(db, ["tax"])
    assert search(db, doc, query) == []


def test_empty_document(db):
    doc = seed(db, [])
    assert search(db, doc, "tax") == []


def test_owner_document_and_version_isolation(db):
    doc = seed(db, ["tax"])
    other = seed(db, ["secret"])
    assert retrieve_bm25(db, "secret", owner_id=doc.user_id, document_id=other.id) == []
    other.user_id = doc.user_id
    db.commit()
    assert search(db, doc, "secret") == []
    assert search(db, doc, "tax", pipeline_version="other") == []
    doc.user.is_active = False
    db.commit()
    assert search(db, doc, "tax") == []


def test_deleted_chunk_and_document(db):
    doc = seed(db, ["tax", "fee"])
    chunk = db.scalar(
        select(DocumentChunk).where(DocumentChunk.document_id == doc.id, DocumentChunk.ordinal == 0)
    )
    db.delete(chunk)
    db.commit()
    assert search(db, doc, "tax") == []
    owner_id, doc_id = doc.user_id, doc.id
    db.delete(doc)
    db.commit()
    assert retrieve_bm25(db, "fee", owner_id=owner_id, document_id=doc_id) == []


def test_non_pdf_sources(db):
    doc = create_document(db, segments=[("tax", "paragraph", 3, None)])
    _, claim = create_claim(db, doc)
    index_claimed_job(db, claim)
    db.commit()
    source = search(db, doc, "tax")[0].sources[0]
    assert source.source_kind == "paragraph" and source.source_index == 3
    assert source.page_number is None


@pytest.mark.parametrize("limit", [0, -1, 101, True, 1.2, "2"])
def test_invalid_top_k(db, limit):
    with pytest.raises(BM25Error, match="invalid_top_k"):
        retrieve_bm25(db, "tax", owner_id=uuid4(), document_id=uuid4(), top_k=limit)


@pytest.mark.parametrize("config", [{"k1": 0}, {"k1": float("nan")}, {"b": 2}, {"b": True}])
def test_invalid_parameters(config):
    with pytest.raises(BM25Error):
        BM25Config(**config)


@pytest.mark.parametrize("query", [None, "a" * 8001, "\ud800"])
def test_invalid_query(db, query):
    with pytest.raises(BM25Error, match="invalid_query"):
        retrieve_bm25(db, query, owner_id=uuid4(), document_id=uuid4())


@pytest.mark.skipif(
    not os.environ.get("TEST_POSTGRES_URL"),
    reason="Requires isolated PostgreSQL via TEST_POSTGRES_URL",
)
def test_postgresql_scope_and_deleted_chunks():
    engine = create_engine(os.environ["TEST_POSTGRES_URL"])
    owner_id = None
    try:
        with Session(engine) as db:
            doc = seed(db, ["చెల్లింపు tax", "भुगतान"])
            owner_id = doc.user_id
            assert search(db, doc, "చెల్లింపు")[0].ordinal == 0
            assert retrieve_bm25(db, "tax", owner_id=uuid4(), document_id=doc.id) == []
            chunk = db.scalar(
                select(DocumentChunk).where(
                    DocumentChunk.document_id == doc.id, DocumentChunk.ordinal == 0
                )
            )
            db.delete(chunk)
            db.commit()
            assert search(db, doc, "tax") == []
    finally:
        if owner_id is not None:
            with Session(engine) as db:
                user = db.get(User, owner_id)
                if user:
                    db.delete(user)
                    db.commit()
        engine.dispose()
