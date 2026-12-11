# Retrieval evaluation: offline simulation and explicit Gemini mode

Run from backend using the existing Python environment:

```powershell
.\.venv\Scripts\python.exe -m evaluation.runner --exploratory --k 2 --candidates 3 --output evaluation/results/synthetic-v1-exploratory-new.json
```

This invokes the real dense, BM25 and hybrid service functions. It uses synthetic
chunks in an in-memory SQLite database and a temporary real Chroma collection.
No development database or existing vector index is used. The default offline mode makes no Gemini API calls. The default
768-dimensional offline hash provider is a lexical simulation, NOT Gemini and
NOT a semantic embedding model. It uses SHA-256 token buckets, never relevance
labels. Results cannot justify reranking or establish real-world retrieval quality.

## Approval safety

The default is **official** mode: only a fully validated, explicitly approved dataset
is accepted. The original legacy synthetic fixture and current human-reviewed multilingual
dataset are not approved, so neither runs in official mode. Use `--exploratory` explicitly
for diagnostic runs. Both JSON and TXT identify the evaluation mode and report approved,
human-reviewed, pending and rejected question counts. Pending combines `draft_unreviewed`
and `in_review`; missing review metadata in legacy synthetic fixtures counts as pending.
Exploratory mode includes all supplied questions, even rejected ones, for diagnosis;
it never changes their status. Invalid authored approval metadata still fails validation.

See [the approval workflow](APPROVAL-WORKFLOW.md) for review attribution, mixed-status
working copies and approved-only export. Official refers to label approval, not Gemini
quality. The default remains offline hash simulation; explicit `--embedding-provider gemini`
uses the production Gemini adapter and makes external API calls.
Output JSON/TXT files must be new; the CLI refuses to overwrite existing files.

## Dataset

synthetic-v1 has 4 documents, 12 chunks and 16 queries: 4 each for English,
Telugu, Hindi and mixed-language text. Categories each contain 4 queries:
reference_keyword, semantic_paraphrase, numerical, no_evidence. Deadline/date
questions occur in the paraphrase category; numerical questions concern a refund
period. Each language has 3 answerable queries and one with no relevant evidence.
Labels are authored synthetic judgments, not independent human validation.

The JSON includes a version, label status, pipeline version, stable 64-character
chunk IDs, source fields, query IDs, document scopes, language/category labels,
and a chunk-ID-to-grade map. Grades range from 0 (irrelevant) to 3 (highly relevant).
The seed uses grade 3 for each single answer; metrics support multiple relevant
chunks and grades. Cross-document relevance labels are rejected.

To expand to 50–100 representative queries, copy and version the dataset, add
document/chunk records with unique stable IDs, then add independently reviewed
query text, language/category and relevance maps. Preserve original text and
source fields. Record reviewers and adjudication notes as extra fields and update
label_status. Include difficult negatives, multi-chunk answers and paraphrases.
Use only approved, sanitized material. Keep a held-out set separate from tuning.

## Metrics and cutoffs

Duplicate IDs are removed, retaining their first occurrence, before cutoffs.
Positive grades count as binary relevance for recall/precision/MRR/hits.

- Recall@K = relevant retrieved in first K / all labelled relevant chunks.
- Precision@K = relevant retrieved in first K / K, even for short result lists.
- MRR = reciprocal of the first relevant rank in the returned candidate list,
  or 0 when absent. This is truncated at candidate_limit, not unbounded MRR.
- nDCG@K uses gain 2^grade - 1, discount log2(rank + 1), and the ideal graded
  ordering of all relevant labels as its denominator.
- Hit Rate@K = 1 if any relevant result appears in the first K, otherwise 0.
- No-evidence queries have null values for these five metrics and are excluded
  from their macro means. Empty-result accuracy is reported separately for them:
  1 for no returned results, 0 otherwise. Group counts expose both denominators.

Dense and BM25 each return up to candidate_limit. Hybrid uses that same limit for
both methods and its fused list; the first K results are the reported final IDs.
RRF constant is 60. Owner/document/pipeline scope is identical. Raw method scores
and score-kind labels are retained, never combined across incompatible scales.

## Output and reproducibility

JSON exports ranked IDs/scores, final top-K IDs, per-query metrics and latency,
macro overall/language/category metrics, dataset SHA-256, version and limits.
The companion TXT provides a concise comparison. Gemini mode also records UTC start/end
timestamps, embedding settings, pipeline version, corpus checksums and SDK versions.
Offline mode retains deterministic null timestamps for existing fixture comparisons. Stable UUIDs, deterministic hash vectors and fixed insertion order
support repeatability; tests compare two complete runs with a fixed test clock.
Do not substitute that clock for real measured latency in benchmark reports.

Latency uses perf_counter around the retrieval service call, excluding setup,
index construction and export. It includes query embedding (simulation or Gemini network latency), SQL and
Chroma reads; hybrid includes both searches and final SQL hydration. Methods run
in fixed order on shared local resources, so cache/order effects remain. Means
are included by group. These are single-run local timings, not production latency
or a statistically controlled performance comparison. ANN tie ordering may change
with dependency versions/platform; keep the project lock and dataset checksum.

Windows can keep Chroma files open until process exit; temporary-directory cleanup
is best effort and may leave OS-temp evaluation files. Nothing is written to the
normal persistent vector directory. No dependency or production scoring change
is needed. Metric testing uses manually calculated examples; DB coverage here is
SQLite plus local Chroma, not PostgreSQL or live Gemini.

## Explicit Gemini evaluation

Set `EMBEDDING_API_KEY` in the ignored backend `.env` or the local process environment.
Never put it in a command argument, frontend variable, source file, report or chat.
The production settings default to `EMBEDDING_PROVIDER=gemini`,
`EMBEDDING_MODEL=gemini-embedding-2` and `EMBEDDING_DIMENSIONS=768`.
No model/dimension override is introduced by the runner.

Gemini mode requires an approved dataset and disallows `--exploratory`. It never falls
back to offline vectors. Missing credentials, invalid embeddings or provider failures
abort evaluation; the CLI does not save a success report. Errors omit provider payloads.
Successful results are labelled `gemini_live_embeddings`; mocked unit-test results
are not evidence of live quality. Even a live run measures this synthetic corpus only.

The current working dataset has 16 approved questions (English 4, Telugu 5, Hindi 3,
mixed 4) and 56 human-reviewed questions. Do not pass the mixed working copy directly.
When authorized to prepare a release, use the existing approved-only exporter first
(the commands below are instructions, not a claim that an export or live run occurred):

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -B -m evaluation.export_approved --source evaluation/datasets/multilingual-realistic-v1-review-working.json --output evaluation/datasets/multilingual-realistic-v1-approved-16.json
.\.venv\Scripts\python.exe -B -m evaluation.runner --embedding-provider gemini --dataset evaluation/datasets/multilingual-realistic-v1-approved-16.json --methods dense bm25 hybrid --k 3 --candidates 10 --output evaluation/results/multilingual-realistic-v1-gemini-approved-16.json
```

Both output paths must be unused. Existing benchmark assets and exports are preserved.
The exporter retains all candidate documents/chunks and only explicitly approved queries.
All original language/category labels are preserved.

Select `--methods dense`, `--methods hybrid`, or a unique combination for a narrower run.
For BM25-only, use `--methods bm25` without the Gemini flag: it requires no embedding
key and constructs no vector store. Combining Gemini mode with BM25-only is rejected
to prevent a misleading live-embedding label.

Corpus chunks use `embed_documents()`, not `embed_query()`, in bounded batches.
The production adapter applies its document/query prefixes and validates output sizes.
Both paths share the same settings/model/dimensions; Chroma validates collection
compatibility and uses cosine distance (lower is closer). Retrieval methods and metrics
are unchanged. SQL uses an isolated in-memory SQLite database, not PostgreSQL; Chroma
uses an OS temporary directory, never the normal index. The export keeps 48 chunks;
an all-method run currently embeds those 48 document inputs plus each of 16 queries
twice (dense and hybrid). Retries may add requests. BM25 makes no embedding requests.

No persistent embedding cache is added. Re-running Gemini calls the provider again;
fixed model/configuration and hashes make the experiment traceable, but provider drift
and ANN/runtime variation can prevent bit-identical results. Latency includes network
time and is not comparable to the offline simulation. Actual token usage/cost is not
currently exposed by the production provider interface, so reports do not invent it.



## Native-language schema v2

See [SCHEMA-V2.md](SCHEMA-V2.md) for implemented source metadata, Unicode offset
rules, rights checks and query validation. Both authored schema v1 and v2 use the
same validator and runner commands. No existing benchmark has been upgraded or
relabelled. Native-source acquisition and question approval remain separate work.

Reports now add document-language and query/document-language-pair groups, plus
answerability splits and counts. Existing answerable quality metrics are unchanged.
Unanswerable queries have separate empty_accuracy and nonempty_rate; answerable
queries have answerable_empty_rate. Distinct returned candidate and top-K counts
are also reported. These additions do not add an abstention threshold to retrieval.
New result files declare result_schema_version 2; existing saved results are untouched.

Real-source Gemini evaluation additionally requires explicit external embedding
permission for every real document. Structural validation does not establish rights
or original-language authorship: reviewers must verify the supporting evidence.
Only synthetic temporary fixtures were used to test this extension.
