"""Document-local Okapi BM25 with positive IDF; no external index or tokenizer."""

import math
import unicodedata
from collections import Counter
from dataclasses import dataclass
from typing import Literal
from uuid import UUID

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.modules.rag.chunking import DEFAULT_PIPELINE_VERSION
from app.modules.rag.retrieval_rows import load_retrieval_rows
from app.modules.rag.vector_store import VectorSource


class BM25Error(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(f"Keyword retrieval failed ({code}).")


@dataclass(frozen=True, slots=True)
class BM25Config:
    k1: float = 1.2
    b: float = 0.75

    def __post_init__(self):
        if (
            type(self.k1) not in (int, float)
            or not math.isfinite(self.k1)
            or not 0 < self.k1 <= 100
        ):
            raise BM25Error("invalid_k1")
        if type(self.b) not in (int, float) or not math.isfinite(self.b) or not 0 <= self.b <= 1:
            raise BM25Error("invalid_b")


@dataclass(frozen=True, slots=True)
class KeywordChunk:
    chunk_id: str
    text: str
    score: float
    document_id: UUID
    ordinal: int
    pipeline_version: str
    sources: tuple[VectorSource, ...]
    score_kind: Literal["bm25"] = "bm25"


def tokenize(text: str) -> list[str]:
    """NFC + casefold; keep letters/numbers and attached marks across scripts.

    Join controls within words are ignored for matching. Punctuation and other
    controls separate tokens. No stemming, transliteration or stop-word removal.
    Decimal Unicode digits map to ASCII; accents and Indic vowel signs remain.
    """
    tokens, current = [], []
    for char in unicodedata.normalize("NFC", text.casefold()):
        category = unicodedata.category(char)
        if category[0] in "LN":
            current.append(str(unicodedata.decimal(char)) if category == "Nd" else char)
        elif category[0] == "M" and current:
            current.append(char)
        elif char in "\u200c\u200d" and current:
            continue
        else:
            if current:
                tokens.append("".join(current))
                current = []
    if current:
        tokens.append("".join(current))
    return tokens


def retrieve_bm25(
    db: Session,
    query: str,
    *,
    owner_id: UUID,
    document_id: UUID,
    top_k: int = 10,
    pipeline_version: str = DEFAULT_PIPELINE_VERSION,
    config: BM25Config | None = None,
) -> list[KeywordChunk]:
    """Score authorized chunks in one document/version; caller owns transaction.

    score = sum(log(1+(N-df+.5)/(df+.5)) * tf*(k1+1) /
                (tf+k1*(1-b+b*length/avg_length))) over unique query terms.
    Corpus statistics include all provenance-backed chunks in this scope.
    Ties sort by ascending ordinal then chunk ID; zero scores are excluded.
    Use a fresh read session. Authorization is at the single SQL snapshot.
    """
    if not isinstance(query, str):
        raise BM25Error("invalid_query")
    try:
        if len(query.encode("utf-8")) > 8000:
            raise BM25Error("invalid_query")
    except UnicodeEncodeError:
        raise BM25Error("invalid_query") from None
    if type(top_k) is not int or not 1 <= top_k <= 100:
        raise BM25Error("invalid_top_k")
    if not isinstance(owner_id, UUID) or not isinstance(document_id, UUID):
        raise BM25Error("invalid_scope")
    if (
        not isinstance(pipeline_version, str)
        or not pipeline_version.strip()
        or len(pipeline_version) > 64
    ):
        raise BM25Error("invalid_pipeline_version")
    config = config if config is not None else BM25Config()
    terms = sorted(set(tokenize(query)))
    if not terms:
        return []
    try:
        rows = load_retrieval_rows(
            db, owner_id=owner_id, document_id=document_id, pipeline_version=pipeline_version
        )
    except SQLAlchemyError:
        raise BM25Error("database_unavailable") from None
    chunks = {}
    for row in rows:
        entry = chunks.setdefault(row.id, (row.text, row.ordinal, []))
        entry[2].append(
            VectorSource(row.source_segment_id, row.source_kind, row.source_index, row.page_number)
        )
    if not chunks:
        return []
    frequencies = {key: Counter(tokenize(value[0])) for key, value in chunks.items()}
    lengths = {key: sum(freq.values()) for key, freq in frequencies.items()}
    average = sum(lengths.values()) / len(chunks)
    if average == 0:
        return []
    idfs = {
        term: math.log1p(
            (len(chunks) - sum(term in f for f in frequencies.values()) + 0.5)
            / (sum(term in f for f in frequencies.values()) + 0.5)
        )
        for term in terms
    }
    results = []
    for key, (text, ordinal, sources) in chunks.items():
        norm = config.k1 * (1 - config.b + config.b * lengths[key] / average)
        score = sum(
            idfs[t] * frequencies[key][t] * (config.k1 + 1) / (frequencies[key][t] + norm)
            for t in terms
            if frequencies[key][t]
        )
        if score > 0:
            results.append(
                KeywordChunk(
                    key, text, score, document_id, ordinal, pipeline_version, tuple(sources)
                )
            )
    return sorted(results, key=lambda item: (-item.score, item.ordinal, item.chunk_id))[:top_k]
