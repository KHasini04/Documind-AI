# Version 2 native-language evaluation datasets

Implemented format, not admission of any real source. No native benchmark or real
questions are shipped here. The automated tests create invented Telugu and Hindi
documents and fictitious approval/rights metadata only in temporary directories.

## Version routing and compatibility

- An authored benchmark declares integer `schema_version: 1` or `2`.
- Version 1 keeps its existing synthetic-document, evidence and review rules.
- The legacy unversioned synthetic fixture still works with `--exploratory`.
- Version 2 adds the document checks below and exhaustive per-document relevance
  judgments. Unknown versions are rejected rather than guessed.
- Dataset `version` is a release identity, distinct from `schema_version`. Chunk
  IDs remain SHA-256 of version, document ID, ordinal and exact chunk text separated
  by newlines. Existing IDs, scores and retrieval algorithms are unchanged.

## Document fields

Every v2 document keeps `id`, `title`, `chunks` and adds:

| Field | Required meaning |
|---|---|
| `synthetic` | Actual JSON boolean. False means source-backed, not generated. |
| `language`, `original_language` | Both the same `en`, `te` or `hi`. A translation cannot be relabelled as a native original. |
| `corpus.path`, `corpus.sha256` | Local sibling UTF-8 corpus filename and SHA-256 of exact bytes. |
| `corpus.encoding`, `newline` | Exactly `utf-8`, `LF`. CRLF is rejected. |
| `corpus.offset_unit` | `unicode_code_point`, matching Python string slices, not byte or grapheme offsets. |
| `corpus.unicode_normalization` | `none`: never silently normalize source text. |
| `corpus.document_start`, `document_end` | Nonempty half-open bounds of the complete document inside the corpus. All chunks must lie inside. |

Synthetic documents require a nonblank `synthetic_note`. They do not require
invented author, publisher or licensing claims. For `synthetic: false`, all
of the following structures are mandatory:

| Structure | Fields and checks |
|---|---|
| `language_verification` | `status: verified`, reviewer, timezone-aware `verified_at`, explanatory `basis`, HTTP(S) `evidence_url` establishing original composition language. |
| `publication` | `authors` list, publisher, HTTP(S) source_url, publication_kind (`original` or `republication`). Empty authors requires authorship_note. Republication requires upstream_url. |
| Publication date | publication_date and publication_date_precision: day (YYYY-MM-DD), month (YYYY-MM) or year (YYYY). Both null when unknown; do not invent precision. Dates are calendar-checked. |
| `rights` | status verified, reviewer, verified_at, rights_holder, license_id with license_url or permission_reference, nonempty evidence list, conditions list. |
| `rights.allowed_uses` | local_storage and text_redistribution must be true. transcription and external_embedding_processing are true, false or null (unknown); unknown is never permission. |
| `source_artifact` | local_file, exact-byte sha256, timezone-aware acquired_at, media_type (application/pdf, text/html or text/plain). The local artifact must exist and match its hash. |
| `scope` | kind complete_article or complete_document. PDFs require positive ordered pdf_page_start/pdf_page_end. Other sources require nonblank start_anchor/end_anchor. |
| `extraction` | method publisher_unicode/pdf_text/ocr/manual, verified true, reviewer, timezone-aware verified_at, correction_history list. OCR/manual require transcription permission. |
| Correction event | source_locator, before, after, reason, reviewer, corrected_at. Before/after must differ. Empty history means no recorded corrections, not automatic source approval. |

All local source references must resolve to files in the dataset directory, including
symlink resolution. Source URLs must be HTTP(S), with a hostname and no embedded
username/password. The validator reads only local files; it never downloads a URL.
All metadata is preserved by the existing approved-only exporter.

These checks enforce structure and consistency, **not legal clearance or factual
truth**. A human must verify licence applicability, original authorship, article
completeness, anchors/page mapping and faithful transcription against the original.
A verified flag is not a signature or proof. Keep supporting permission records.

## Queries, evidence and human approval

Query language is en, te, hi or mixed. Mixed queries require
`language_components`, a unique list of at least two of en/te/hi. Single-language
queries can omit that list or supply exactly their own language.

V2 requires a relevance entry for **every** chunk of the selected document:
0 irrelevant, 1 partially relevant, 2 highly relevant. Cross-document IDs are
forbidden. Expected relevant IDs must equal the positive judgments exactly.
Every positive judgment needs one nonempty quote contained in that chunk, its
exact source_ref, and a nonblank explanation. Chunk text must exactly equal
the corpus slice and its ID must match the content hash.

For an unanswerable query:
- no_evidence is true, category is no_evidence, and no_evidence_reason is nonblank.
- Every metric relevance grade is 0; expected_relevant_chunk_ids and evidence are empty.
- Existing separate abstention-context review metadata remains available. Context
  cannot change answerability or supply a positive metric grade.
- A human must check absence against the **whole selected document**. An empty
  evidence list cannot prove that information is absent.

Existing review statuses and attribution rules are unchanged. New questions start
unapproved. Official evaluation requires every supplied question to be approved.
Source verification is separate from question approval. The historical fixed
13-question batch command must not be reused for new native-source decisions.

## Reporting and metric denominators

Existing keys and formulas remain; result_schema_version is now 2 (an additive
report extension, independent of dataset schema). Rows add document_language,
language_pair, language_components and answerability. Summaries include:

- Existing overall, language:<query language>, category:<category>.
- document_language:<language> and language_pair:<query>-><document>.
- answerability:answerable and answerability:unanswerable.
- Each existing dimension split again by answerability, with query counts.

Mixed queries count once under mixed, not once per component. Legacy documents
without language metadata are reported as unknown, never guessed to be English.
Groups with no observations are absent; undefined metric means are null/n/a.

| Metric | Population / definition |
|---|---|
| Recall@K, Precision@K, MRR, nDCG@K, Hit Rate@K | Answerable queries only; existing definitions unchanged. Precision denominator is K even for short results. |
| MRR | First relevant rank in returned candidate list; not silently changed to MRR@K. |
| empty_accuracy | Unanswerable only: 1 for empty returned list, otherwise 0. |
| nonempty_rate | Unanswerable only: 1 for any returned result, otherwise 0; complement of empty_accuracy. |
| answerable_empty_rate | Answerable only: 1 for an empty returned list. |
| returned_count | Number of distinct returned candidate IDs per query (mean in summaries). |
| top_k_returned_count | Number of distinct returned IDs after K cutoff (mean in summaries). |

All IDs are deduplicated before counts/cutoffs. Quality scores are null on
unanswerable queries, not misleading zeros or perfect scores. Means exclude nulls;
answerable/unanswerable counts expose the denominators. Latency is still measured
around retrieval, separately from setup.

Dense nearest-neighbour search currently returns candidates even for unrelated
questions when chunks exist. Hybrid can retain those candidates. No abstention
threshold, reranker or answer-generation behavior is introduced. Thus low
empty-result accuracy describes current retrieval behavior, not a metric bug.

## Validation and evaluation commands

The existing CLI accepts either schema without new flags:

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -B -m evaluation.validate_benchmark evaluation/datasets/<new-v2-dataset>.json
```

Use the existing approval/export workflow only after independent review. Existing
runner flags, official/exploratory gates and new-output-only rules are unchanged.
Offline mode remains explicitly hash simulation; BM25-only needs no embeddings.
For any future real-source Gemini run, all real documents must explicitly allow
external_embedding_processing before provider construction or any network call.
This also applies to unused documents retained in an export, because the existing
runner indexes all supplied documents. There is no simulation fallback.

## Remaining source-admission work

Obtain separate authorization before acquisition. Verify original composition,
publisher/author/date, reuse and external-processing rights, complete boundaries,
readable Unicode and exact provenance. Then acquire/hash artifacts, review extraction,
build a separate v2 corpus and unapproved questions, independently check negatives
and grades, and use the existing approval/export process. Neither this schema nor
passing synthetic tests admits the four conditional candidates.
