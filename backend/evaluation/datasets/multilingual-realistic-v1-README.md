# Realistic multilingual benchmark v1 — HUMAN REVIEWED, NOT APPROVED

This is synthetic benchmark material, not real institutional policy, legal or
employment advice. All institutions, people, identifiers, rules and events are
fictional. The documents imitate common administrative formats. No private user
documents or external source documents were used.

## Assets and counts

- `multilingual-realistic-v1.json`: runner-compatible dataset and recorded human-review judgments.
- `multilingual-realistic-v1-corpus.md`: the actual source document text, containing
  12 separately identified documents with headings and structured tables.
- 48 presegmented chunks: 36 paragraphs and 12 tables; four per document.
- 72 questions: English 18, Telugu 18, Hindi 18, mixed language 18.
- 60 answerable questions; 12 explicitly unanswerable within their selected document.
- 74 positive answer-supporting chunk judgments: 49 grade-2 and 25 grade-1 judgments.
  Each of the 12 multi-condition questions has two partially relevant passages.
  All other passages in each question's selected document are labelled grade 0.
- All 72 query records and the dataset itself are `human_reviewed`. Zero are `approved`; reviewer names and review dates remain null.

| Category | Count |
|---|---:|
| reference_keyword | 12 |
| semantic_paraphrase | 6 |
| terminology_mismatch | 6 |
| numerical_date | 12 |
| multi_condition | 12 |
| table_evidence | 12 |
| no_evidence | 12 |

Documents cover academic regulations, examination/attendance rules, scholarships,
internship notices, a fictional government scheme, an employment offer, research
protocol, research-data policy, fees, calendar/timetable, administrative certificates,
and employee leave rules. Scope, exceptions, deadlines and tables are separated to
require passage selection rather than matching an entire short document.

**All source documents are English.** Telugu, Hindi and mixed-language questions
therefore test cross-language retrieval into English sources, not same-language
Telugu/Hindi source comprehension. This is intentional coverage, but not a balanced
multilingual corpus. Native-language source documents should be added in a later
version. The language/category allocation is balanced overall, not a full factorial
design: some categories correlate with language. Do not use those slices to infer
that a method is intrinsically better for one language.

## Schema, identity and evidence

The existing evaluation schema is retained: version, label_status, pipeline_version,
documents/chunks, queries, document_id, language, category, text and relevance map.
Additional fields describe titles, synthetic status, ordinal, source_ref, evidence,
expected_relevant_chunk_ids, no_evidence and review history.

Chunk IDs are SHA-256 of `version + newline + document_id + newline + ordinal +
newline + exact_text`, encoded as UTF-8. They are derived from the actual saved
passages, not guesses at IDs in a production database. These are manually curated
benchmark chunks, not outputs claimed to come from the production chunker.

Each source_ref identifies the corpus file and a half-open `[start,end)` span in
Unicode character offsets after UTF-8 decoding (not byte or UTF-16 offsets).
The slice must exactly equal the chunk text. Every positive judgment quotes exact
supporting text, repeats the source reference, and explains its role. Full-passage
quotes deliberately retain conditions and exceptions; reviewers may narrow quotes.
All page numbers are null because the Markdown corpus has no authoritative pages.

Grades in this dataset are 0=irrelevant, 1=partially relevant, 2=highly relevant.
The existing evaluator accepts this subset of its 0..3 scale; metrics need no
change. Multi-passage answers use grade 1 for each necessary but incomplete passage.
For no-evidence questions, all four grades are 0, evidence and expected IDs are empty,
and no_evidence_reason records the scope limitation. Absence cannot be established
by an exact quote; it requires reviewing the entire selected document.

## Human review workflow

The preserved workbook records completed human review, not approval. Historical draft
sections and blank checklist fields remain for audit purposes; they do not override the
current JSON status. Three answer-supporting grades were corrected and one Grade 1
abstention-context judgment was recorded separately. For `research-q06`, metric relevance
remains 0 and `no_evidence` stays true. Three retention discussions concern two distinct
query/chunk pairs. No approval or attribution is inferred from these records.

Follow [APPROVAL-WORKFLOW.md](../APPROVAL-WORKFLOW.md). Use a separate working copy
beside the source corpus for any future review changes. Give incremental working copies
the dataset-level `mixed_review` label; question statuses stay explicit. The preserved
72-question source and workbook must not be overwritten by approval exports.

Only a real human decision with a nonblank reviewer, timezone-aware ISO timestamp and
explanatory notes qualifies as `approved`. Preserve evidence and previous review history;
append the actual decision history in the working copy. Automated validation cannot
verify a person's identity or decide whether an answer is supported.

Export with `python -m evaluation.export_approved --source <working-copy.json>
--output <new-sibling-approved.json>` (one command). The exporter validates the complete
source and writes only approved questions, preserving their IDs, evidence, grades and
history. It never approves a question, refuses overwrites and rejects an empty selection.
Keep the export beside the corpus; do not change `version` merely to label a subset,
because chunk IDs are content hashes that include that version. Export metadata identifies
the subset and records the source checksum and status counts.

## Validation and later use

From `backend`:

```powershell
.\.venv\Scripts\python.exe -m evaluation.validate_benchmark
.\.venv\Scripts\python.exe -m pytest tests/test_rag_benchmark_dataset.py tests/test_rag_evaluation.py -q
```

These verify source spans/content-derived IDs, unique references, scope, grades,
labels, evidence completeness, status metadata, counts and compatibility with the
existing loader/metrics. The legacy evaluation tests exercise the OLD 16-query
fixture using offline fake embeddings; they do not benchmark this new dataset.

For a deliberately exploratory run of the current unapproved dataset, explicitly opt in:

```powershell
.\.venv\Scripts\python.exe -m evaluation.runner --exploratory --dataset evaluation/datasets/multilingual-realistic-v1.json --k 3 --candidates 10 --output evaluation/results/multilingual-realistic-v1-exploratory-new.json
```

Official evaluation instead requires an approved export and omits `--exploratory`.
The command above uses lexical hash embeddings, NOT Gemini, and is shown for future use
only. No retrieval comparison or embedding evaluation was run on this dataset
during preparation. Existing synthetic-v1 results are preserved. Real semantic
evaluation requires a separately approved provider or saved embedding workflow.

## Limits

Twelve short, clean, authored documents cannot represent OCR errors, long documents,
real table extraction, institution-specific jargon, or the range of natural student
questions. Some questions need arithmetic or condition composition; retrieval metrics
measure evidence selection, not whether a model can answer correctly. Single-document
scope cannot measure document routing or cross-document answer synthesis. Full-passage
judgments and grade-1 multi-evidence scoring need human calibration. No results here
establish real-world retrieval quality or justify reranking.
