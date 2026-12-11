# BM25 keyword baseline

`retrieve_bm25(db, query, owner_id=authenticated_owner_id, document_id=...,
top_k=10, pipeline_version="chunk-v1", config=BM25Config())` returns KeywordChunk
records with text, ordinal, pipeline version, document ID, BM25 score and complete
persisted source references. No external service or new dependency is required.
Dense retrieval is unchanged.

## Scoring

Okapi BM25 with positive IDF, k1=1.2 and b=0.75:

    idf(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5))
    score = sum(idf(t) * tf(t)*(k1+1) /
                (tf(t) + k1*(1-b+b*length/average_length)))

Sum over unique query tokens; repeating a query term does not boost it. N and
average length use all provenance-backed chunks in the selected document and
pipeline, including tokenless chunks. Each chunk is counted once even with
multiple source references. Positive scores rank descending, then ordinal and
chunk ID ascending. Zero-score results are omitted. Scores are relevance values,
not probabilities and not comparable to cosine distances or other documents.

The positive IDF and defaults follow the documented BM25 choices in
[Lucene](https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/similarities/BM25Similarity.html).
This implementation uses the explicit formula above, not Lucene's implementation
or length encoding. Parameters are configurable: 0 < k1 <= 100 and 0 <= b <= 1.

## Tokenization

Unicode NFC normalization and case folding are applied equally to queries and
chunks. Unicode letters and numbers form tokens, and attached combining marks
(including Telugu and Hindi vowel signs/viramas) are preserved. Decimal digits
in different scripts map to ASCII digits. Internal ZWJ/ZWNJ are ignored for
matching. Punctuation, whitespace and other controls separate tokens. Accents
remain meaningful. No English stemming or stop-word removal is applied.

Dates and references are component matches: `17/11/2026` becomes `17`, `11`,
`2026`; `REF-AB123` becomes `ref`, `ab123`. This is not phrase or exact-date
matching and can match another date sharing components. Undelimited mixed-script
words stay one token. Inflections, Telugu compounds, Hindi suffixes, synonyms,
transliteration, OCR mistakes and alternate spellings are not resolved. Joiner
removal can merge orthographic variants. Language-specific normalization and
stemming are deferred until measured evaluation demonstrates a benefit.

## Security and transactions

One SQL statement joins document ownership, active users, chunks, provenance,
and same-document source segments. It selects scalar values rather than cached
ORM entities. Only completed documents and the requested version participate.
Missing/unauthorized documents return no results. Authentication itself remains
the caller's responsibility. Use a fresh read session with no pending writes;
authorization and content reflect that SQL statement's snapshot. No commit,
rollback, cache, secondary index or deletion is performed by retrieval.

Empty or punctuation-only queries and empty/tokenless corpora return no results.
Invalid types, invalid top-K (outside 1..100), invalid scope/version or queries
over 8,000 UTF-8 bytes raise safe BM25Error codes. SQL errors are wrapped without
raw database details. Original chunk text and page numbers are never normalized
or fabricated in output.

## Limits and verification

This baseline scans and tokenizes the entire selected document on every request,
using memory proportional to its chunk/provenance/token volume. Large-document
latency requires evaluation before production scaling. No index-completion gate,
phrase scoring, cross-document statistics, hybrid fusion or reranking is added.
Synthetic tests establish deterministic behavior, not real-world language quality.
The optional PostgreSQL test uses TEST_POSTGRES_URL and requires isolated tables;
default tests use in-memory SQLite. No migrations are needed.
