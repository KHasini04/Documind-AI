# Human approval and safe benchmark evaluation

## Status meanings

| Status | Meaning |
| --- | --- |
| `draft_unreviewed` | Generated or authored draft; no completed human review is claimed. |
| `in_review` | A human review is in progress; still pending. |
| `human_reviewed` | Review completion is recorded, but explicit approval is absent. |
| `approved` | A human explicitly accepted the question and judgments, with valid attribution. |
| `rejected` | A human explicitly rejected the question, with attribution and explanation. |

`mixed_review` is a **dataset label only**, never a question status. It permits incremental
work: different questions may have different valid statuses. Every question still gets
full validation. Other dataset labels are uniform claims: each question must match the
label, including `approved` and `human_reviewed`. A mixed dataset is not official input,
even if all its questions happen to be approved; use the exporter to create the release.

The preserved multilingual-realistic-v1 source currently has 72 human-reviewed questions
and zero approved questions. No names, dates or approvals were invented. The original
workbook's historical draft sections remain intact.

## Human review and explicit approval

1. Preserve the original JSON, corpus and workbook. If approval work is authorized,
   make a separately named working JSON copy **in the same directory** and set only
   its dataset label to `mixed_review`. Do not use the builder to recreate reviewed data.
2. Read the entire selected document and all candidate chunks. Verify question ID,
   language, category, natural wording and translation, document scope, each grade,
   expected positive IDs, exact quotes, source spans and judgment explanations. Check
   dates, arithmetic, exceptions and missing relevant evidence. No-evidence decisions
   require inspecting the whole document; do not substitute outside knowledge.
3. A human explicitly decides approval/rejection. Record their actual nonblank
   `review.reviewer`, `review.reviewed_at` (ISO 8601 including `Z` or a timezone offset),
   and `review.notes` explaining the decision. Use a consistent accountable reviewer
   identifier; the code cannot authenticate it. Never fill in guessed names or dates.
4. Preserve `original_review`, `original_relevance` and earlier history. Append the
   actual decision and any authorized correction to `review.history`; the validator
   requires a history list but cannot authenticate events or enforce their narrative.
   Change a question status only on explicit human instruction. The fixed accepted-batch command below records only decisions already explicitly
   accepted by the project owner; it does not make question-level decisions.
5. Run validation. It checks review metadata, content-derived IDs, corpus spans, grades,
   expected IDs and evidence consistency. It does not prove semantic correctness.

The research-q06 contextual Grade 1 remains metadata supporting abstention, not answer
support. Its metric grade stays 0, expected answer IDs stay empty and no_evidence stays
true. Export and mode selection do not modify any metric or contextual judgment.

## Export an approved-only subset

From `C:\Projects\DocumindAI\backend`, using actual filenames for a future working copy:

```powershell
.\.venv\Scripts\python.exe -m evaluation.validate_benchmark evaluation/datasets/review-working.json
.\.venv\Scripts\python.exe -m evaluation.export_approved --source evaluation/datasets/review-working.json --output evaluation/datasets/review-approved.json
```

The output must be a **new sibling .json file**. Existing files, including the source,
are never overwritten. No approved questions means an error and no output. Invalid or
incomplete approval/rejection metadata anywhere in the source also aborts the export,
even if that question would have been excluded. Source validation is never bypassed.

The exporter retains only `approved` queries in original order, without changing any
selected query field or review history. All document/chunk records are retained unchanged
so relative corpus paths, stable IDs and provenance stay valid. Excluding questions does
not remove candidate document chunks. The original version is retained because chunk
IDs incorporate it. Top-level `export` metadata identifies `approved_benchmark_subset`,
records the source filename and SHA-256, original status counts and selected query IDs.
It contains no invented reviewer or date. Repeated exports of identical input are identical.

## Official versus exploratory evaluation

Official is the default, both in the CLI and `evaluate()`. It requires dataset label
`approved`, schema version 1, nonempty queries, every query explicitly approved with valid
metadata, and full benchmark validation. Failure occurs **before** any temporary database,
embedding simulation or vector index is created. Approved full datasets may also be used;
an export manifest is provenance information, not an authentication credential.

```powershell
.\.venv\Scripts\python.exe -m evaluation.runner --dataset evaluation/datasets/review-approved.json --k 3 --candidates 10 --output evaluation/results/approved-run-new.json
```

Exploratory mode requires an explicit opt-in and is useful for development diagnostics:

```powershell
.\.venv\Scripts\python.exe -m evaluation.runner --exploratory --dataset evaluation/datasets/multilingual-realistic-v1.json --k 3 --candidates 10 --output evaluation/results/exploratory-run-new.json
```

These commands document future use; this implementation task does not evaluate the
72 real benchmark questions. Tests use temporary synthetic copies only.

Exploratory mode includes all supplied questions, including rejected questions. It is
not an approval mechanism. Authored benchmarks still receive full validation, including
any approval metadata. The old synthetic-v1 fixture lacks per-query review metadata;
it is accepted only for exploratory runs and its 16 queries count as pending.

JSON contains `evaluation_mode` (`official` or `exploratory`), dataset label/checksum,
`review_status_counts`, and each result row's review status. TXT includes a prominent
mode banner, dataset label, and approved/human-reviewed/pending/rejected counts.
Pending combines draft_unreviewed and in_review. Counts refer to questions, not the
three retrieval methods' result rows. JSON and TXT outputs must have new filenames.
Old archived example reports predate these labels and are not evidence of approval.

**Official does not mean real-world semantic quality.** The default uses the offline hash
provider. Explicit `--embedding-provider gemini` uses the production adapter and requires
approved input and local credentials; it never falls back to simulation. Evaluation uses
isolated SQLite and temporary Chroma (BM25-only does not need Chroma). See the evaluation
README for release/export and live-run commands. A live synthetic run is not real-world validation.
Retrieval algorithms, scores, metrics and cutoffs are unchanged. Source integrity and
approval checks are stricter, but human identity, judgment quality and real-world
representativeness remain outside automated validation. No cryptographic approval
signature or reviewer authorization system is implemented.

## Apply the explicitly accepted 13-question batch

The existing `evaluation.review` module now provides a narrowly scoped batch workflow.
It is pinned to the project owner's 13 accepted decisions and the original working-copy
SHA-256. It is not a general-purpose automatic approval tool. The original dataset,
corpus, workbook, backup and existing exports are never write targets.

From `C:\Projects\DocumindAI\backend`, preview without modifying any files:

```powershell
.\.venv\Scripts\python.exe -B -m evaluation.review
```

The preview lists all 13 question IDs, all 14 grade changes (across 11 questions), proposed
review counts, complete benchmark validation and protected-file SHA-256 values.
Scholarship-q04 and policy-q04 receive approval notes without grade changes. The proposed
counts are 16 approved and 56 human_reviewed. The three previous approvals and other
56 questions are preserved exactly. A preview timestamp is provisional; nothing is approved
on disk by previewing.

**Only after a separate explicit approval to apply the preview**, the write command is:

```powershell
.\.venv\Scripts\python.exe -B -m evaluation.review --write
```

Do not run the write command as part of implementation verification. Tests exercise its
Python API only on temporary copies of all assets. No export or evaluation is triggered.

Before previewing or writing, the command verifies the designated working filename, its
pinned original SHA-256, its byte-for-byte equality with the existing backup, and the nine
protected-file checksums. It rejects arbitrary decision changes, missing questions and
unexpected starting grades/statuses. No command-line option bypasses those checks.
`--dataset` permits an identically named copy in another directory, provided all pinned
sibling assets are present; this supports isolated tests.

The proposal is a deep copy. Existing `original_review`, `original_relevance` and history
are preserved. New history records include old/new grades and approval events with prior
relevance, evidence, expected IDs and review metadata. Active positive-evidence entries
and expected IDs are kept consistent; removed evidence remains in history. New positive
entries quote the existing source chunk and preserve its source reference. The actual
write invocation generates a fresh Asia/Kolkata ISO timestamp and records `Project owner`.

The implementation reuses `validate(path, data=proposal)`, validates the flushed temporary
file, repeats preflight immediately before an atomic replacement, and validates saved data
and protected checksums afterward. A failed pre-replacement check leaves the working file
untouched and cleans up its own temporary file. A repeated write is refused because the
working file no longer has the original checksum.

Run this local maintenance operation with no concurrent editors or review writers. Atomic
replacement prevents partial files, but there is no filesystem-wide lock against another
program changing a file between the final check and replacement. A post-save verification
failure is reported; it does not silently roll back or claim that nothing was written.
Approval attribution records the owner's decision; it does not authenticate human identity.

No schema migration, embedding request, retrieval evaluation or approved export is involved.


## Schema v2 source and question review

The implemented [v2 schema](SCHEMA-V2.md) separates source admission from question
approval. Real documents require verified language provenance, rights, complete
source boundaries and extraction metadata before benchmark validation succeeds.
These metadata flags record human decisions; validation cannot itself verify a
licence, an original composition language or a faithful transcription.

The question statuses, approval attribution requirements and approved-only export
rules above apply unchanged to v2. Mixed-status working copies remain supported.
Do not approve a question merely because its source metadata validates. Check
answerable evidence and whole-document absence for unanswerable questions.
V2 requires explicit grades for every candidate chunk in its selected document.

The existing fixed accepted-decision batch remains specific to its historical v1
questions and checksum. It is not a generic approval command for native documents.
Create future native-source working copies separately; never modify the protected
v1 corpus, workbook, approved decisions or saved evaluation results.
