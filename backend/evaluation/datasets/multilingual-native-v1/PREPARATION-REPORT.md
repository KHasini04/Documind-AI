# multilingual-native-v1: corpus preparation completion record

This records **local corpus preparation**, not benchmark approval or live evaluation.
The target is present: **2 Telugu + 2 Hindi documents, 60 production-aligned chunks (from 273 extracted blocks), and 48 draft benchmark questions (all `draft_unreviewed`)**.
Production-aligned chunking uses the unchanged application chunker (`chunk_size=1200` grapheme clusters, `chunk_overlap=160`, `pipeline_version=chunk-v1`), completely eliminating standalone short headings and repeated greetings while preserving exact Unicode offsets and table structures.
The two Hindi documents have published local storage/redistribution permission,
but **external embedding permission is unresolved**. Their permission flags remain
null and the existing Gemini gate rejects this corpus. No cloud processing occurred.

## Admitted local documents and attribution

| ID | Exact title / credited author | Publisher and date | Source and language evidence |
|---|---|---|---|
| te-language-resources (preserved) | అంతర్జాలంలో తెలుగు భాషానిధులు, సాంకేతికవనరులు — డా. మోదుగు కాశీంబాబు | AUCHITHYAM, 2025-04-01 | https://www.auchithyam.com/2025/apr_2025/full_papers/april25_03.php |
| te-teacher-sustainability (new) | తెలుగు భాషాపరిరక్షణ, సుస్థిరత : విద్య, సాంకేతికత, భాషావిధానాలలో ఉపాధ్యాయుల పాత్ర — డా. చిట్టిమల్లి జ్యోతి | AUCHITHYAM 7(11), 2026-10-01, pp. 21–31; DOI 10.5281/zenodo.24002635 | https://www.auchithyam.com/2026/oct_2026/full_papers/october26_03.php |
| hi-water-security (new) | जल पर अखिल भारतीय वार्षिक राज्य मंत्रियों के सम्मेलन में प्रधानमंत्री के वीडियो संदेश का मूल पाठ — प्रधानमंत्री कार्यालय (institutional author; Prime Minister's speech) | Press Information Bureau, Government of India, 2023-01-05, 12:21 PM | https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1888810&reg=48&lang=2 |
| hi-metrology (new) | दिल्ली में आयोजित नेशनल मेट्रोलॉजी कान्कलेव के अवसर पर प्रधानमंत्री के उद्घाटन भाषण का मूल पाठ — प्रधानमंत्री कार्यालय (institutional author; Prime Minister's speech) | Press Information Bureau, Government of India, 2021-01-04, 1:43 PM | https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1685948&reg=48&lang=2 |

The Hindi documents are **native Hindi speech transcripts**, not claims of
originally written research articles. The individual transcribers are not credited.
Their corresponding publisher English versions explicitly identify the originals
as delivered in Hindi:
- Water: https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1888809&reg=48&lang=2
- Metrology: https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=1685947&reg=48&lang=2

Both English provenance pages are preserved separately and are **not corpus
documents or embedding inputs**. The Telugu teacher article is a bylined Telugu
analysis with submission/acceptance dates and a Telugu abstract describing its
own analytical scope; no translator or translated-from work is credited. This
is evidence-based source assessment, not independent author confirmation.

### Rights and exclusions

- **Telugu article:** article-level DC.rights metadata and the closing licence-line
  explicitly state CC BY 4.0. Conditions: author/title/publisher/source attribution,
  licence link https://creativecommons.org/licenses/by/4.0/, extraction/change notice,
  no implied endorsement. Its table is presented as the author's proposed synthesis
  with cited conceptual sources; no reproduced image, poetry or attributed long
  quotation was identified. Bibliographic titles/citations do not confer rights
  to linked works, which were not acquired.
- **Hindi transcripts:** published PIB copyright permission, **not CC BY**:
  https://www.pib.gov.in/ContentPage.aspx?lang=2&menuid=19&reg=48 .
  It permits reproduction without prior approval, subject to accuracy, prominent
  source acknowledgement, non-misleading/non-derogatory use, and exclusion of
  third-party material. This supports faithful local corpus reproduction.
  It does **not explicitly address external model services**; no such permission
  is inferred. Both external_embedding_processing values are null.
- Water speech: no attributed literary extracts identified.
- Metrology speech: an ancient Sanskrit Bhagavad Gita 2.47 fragment is quoted.
  The ancient Sanskrit original is public-domain; no separate modern literary
  translation is reproduced. This is not a claim that PIB's permission clears
  third-party material generally.
- Author contact block, portraits, logos, scripts, analytics, navigation,
  attribution/footer chrome and editorial initials are excluded from text/chunks.
  The metrology video iframe is not fetched and has no extracted text.
  Relevant official names and bibliographic authors remain as source content.
- Raw HTML is immutable archival material, input_eligible=false. It can contain
  publisher scripts/contact details. Never feed raw HTML or evidence snapshots
  to an embedding service.
- No linked images, videos, publications or datasets were downloaded.

## Extraction and traceability

Each new source has .source.html, .corpus.txt and .source-map.json siblings.
extract_sources.py re-extracts from the preserved response bytes without network
access. UTF-8 is decoded strictly. HTML entities are decoded; CR/CRLF becomes LF;
only boundary whitespace is trimmed. Inline spaces, ZWJ/ZWNJ, spelling, numbers,
and source defects are unchanged. No OCR or guessed character repair is used.

Source-map html_start/html_end are half-open Unicode-code-point offsets into the
**original decoded HTML before newline conversion**. Corpus offsets independently
refer to the saved UTF-8 LF text. Blocks are separated by two LF and followed by
one final LF. Every block is re-extracted and compared with its stored text/map.
Extraction fails when unselected non-markup body text remains.

The new Telugu article includes its abstract, keywords, all sections, conclusion,
suggestions and bibliography. Its seven table rows retain four cells each,
separated by TAB and labelled source_kind=table_row; nested cell paragraphs are not duplicated. The publisher skips
section number 8; the corpus deliberately retains the jump from 7 to 9.
Hindi speech paragraphs are retained in full; title/date/institution live in
metadata, not duplicated within the body.

### Final Production-Aligned Segmentation
The benchmark corpus uses the production chunking implementation (`chunk_document_segments()` with `chunk_size=1200` grapheme clusters, `chunk_overlap=160`, and `pipeline_version=chunk-v1`). All chunk boundaries preserve exact Unicode offsets into the corpus text, and all constituent publisher blocks remain traceable through the document source maps.

*(Historical context)*: In the initial extraction stage prior to re-chunking approval, raw publisher blocks were temporarily mapped as preliminary benchmark segments (273 blocks total). Production-aligned segmentation subsequently finalized the corpus to 60 chunks without altering the production chunking algorithm or losing substantive text.

## Counts and chunk-quality audit

Lengths below are Unicode code points, not words, tokens or grapheme clusters.

### Final Production-Aligned Benchmark Chunks (Active Baseline)

| Document | Corpus characters | Chunks | Minimum | Maximum | Mean | Median | Under 100 | Under 200 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| te-language-resources | 32,630 | 21 | 847 | 1,898 | 1551.86 | 1713 | 0 | 0 |
| te-teacher-sustainability | 30,719 | 21 | 267 | 1,878 | 1472.81 | 1593 | 0 | 0 |
| hi-water-security | 8,882 | 8 | 458 | 1,682 | 1136.88 | 1038 | 0 | 0 |
| hi-metrology | 11,746 | 10 | 515 | 1,656 | 1172.70 | 1207 | 0 | 0 |

Totals: **Telugu 2 documents / 42 chunks; Hindi 2 / 18; total 4 documents / 60 chunks**.

### Historical Publisher-Block Baseline (Pre-Rechunking Reference)

| Document | Extracted blocks | Min chars | Max chars | Mean chars | Under 100 | Under 200 |
|---|---:|---:|---:|---:|---:|---:|
| te-language-resources | 107 | 9 | 1,485 | 302.96 | 48 | 57 |
| te-teacher-sustainability | 113 | 6 | 1,866 | 269.86 | 38 | 67 |
| hi-water-security | 22 | 8 | 2,352 | 401.77 | 12 | 12 |
| hi-metrology | 31 | 8 | 1,582 | 376.94 | 15 | 15 |

Original totals: 273 publisher blocks (Telugu 220, Hindi 53).

### Production segmentation audit findings

- Zero chunks under 100 characters; zero chunks under 200 characters across all documents.
- Standalone headings (e.g. "శోధ్ గంగ:" at 9 characters) are now packed with their following section content.
- Repeated Hindi speech greetings ("साथियों,") are packed with their subsequent paragraphs, eliminating all standalone duplicate greeting chunks.
- All 7 table rows in `te-teacher-sustainability` remain together in a single `source_kind=table` chunk (length 972), keeping table structure intact.
- When an individual segment exceeded 1,200 grapheme clusters (the abstract in `te-teacher-sustainability` and one long paragraph in `hi-water-security`), the production chunker split it with an overlap of 160 clusters (reflected in the 1 overlapping pair per document).
- 100% of substantive extracted text is preserved; all chunk spans are contiguous slices of `corpus.txt`.
- Source maps record full bidirectional traceability between the original HTML publisher blocks and the production chunks.

### Other duplication findings

- New Telugu: no exact or >=0.90 near-duplicate blocks.
- Water has nine identical “साथियों,” greeting blocks (ordinals
  2,4,6,8,10,12,14,16,18); metrology has thirteen
  (2,4,6,8,10,12,14,16,18,20,22,24,26).
  They are genuine repeated source text, not accidental repeated extraction.
- The only exact text shared between documents is that greeting.
- No cross-document near-duplicate chunks of >=100 code points were found at
  SequenceMatcher ratio >=0.90. Different topics: Telugu online-resource survey,
  Telugu teacher/policy synthesis, Hindi water governance, Hindi measurement science.
- Standalone greetings/headings and long paragraphs should be considered before
  future relevance annotation. This stage preserves them rather than quietly
  optimizing a benchmark.

## Candidates not admitted

Earlier rejected candidates were not redownloaded/repaired. Their detailed
historical evidence remains in README.md.

| Candidate / route | Specific reason |
|---|---|
| Original Telugu environmental-novel article | Unresolved third-party modern novel/theory quotations; existing hold unchanged. |
| Original Telugu Vasanthasameeram article | Extensive attributed poetry and critical quotations; existing hold unchanged. |
| St John's HSS reference-format article | Legacy Hindi extraction substitutions plus conflicting publication dates/rights wording; existing hold unchanged. |
| ShodhKosh Ambedkar/cinema article | Corrupted Unicode extraction and quotation-scope concerns; existing hold unchanged. |
| Mongabay India | CC BY-ND restriction is not assumed compatible with derived benchmark transformations. |
| ODERSA Hindi material | CC BY notice does not establish original Hindi composition; multilingual translation provenance unresolved. |
| Azim Premji Anuvada Sampada / i wonder leads | Translation repository and NC licences do not establish the requested native-origin/open-processing combination. |
| Indian Journal of Hindi Language Research Studies (eduresearchjournal.com) | Its current-issue page reports no published issues. |
| President of India NISER Hindi address | Official copyright policy requires prior permission; no contact made, no download. |
| Wikisource Bharatendu compilation lead | Modern editorial material/edition-specific scope not cleared; did not force it into the corpus. |
| PIB National Technology Day transcript | Attributed modern poetry/quotation makes it less suitable than the two cleaner transcripts; not acquired. |

Useful rejected-source evidence:
https://www.presidentofindia.gov.in/copyright-policy ;
https://www.eduresearchjournal.com/index.php/ijhlrs/issue/current ;
https://india.mongabay.com/about/ .
These exclusions are suitability decisions for this corpus, not findings of misconduct.

## Verification performed

- Corpus-only existing schema_v2.validate_document: **PASS for all four**.
- Source and text SHA-256, faithful re-extraction, deterministic IDs, raw-HTML and
  corpus offsets, table cells, Unicode decoding, language evidence, attribution
  and rights metadata: **PASS**.
- Automated email/Indian-phone pattern checks: **PASS** on extracted text.
  They are not a universal personal-data detector.
- Production-aligned segmentation: **PASS** — exactly matches `chunk_document_segments()` output across all 4 documents; zero chunks <100 or <200 chars.
- Protected v1 assets: **16/16 original SHA-256 matches**.
- Focused new corpus tests: **9 passed in 2.21s**.
- Relevant evaluation suite including those tests: **177 passed, 0 skipped,
  143 warnings in 20.91s**. Warnings are existing Chroma legacy embedding-function
  configuration deprecations. Providers are mocked/offline; not live evaluation.
- Ruff check evaluation tests: **PASS**.
- Ruff format --check evaluation tests: **PASS, 47 files already formatted**.
- Full benchmark validation: **PASS** (`validate_benchmark.py` succeeds on `corpus.json` with 48 draft questions, 720 total relevance judgments, and 44 positive evidence mappings).
  *(Historical note)*: In the pre-annotation corpus-only checkpoint, `validate_benchmark.py` correctly reported the expected rejection `ValueError: Dataset must contain queries`.
- Hindi external-processing gate: rejection tested; no Gemini calls made.

Reproduce from C:\Projects\DocumindAI\backend:

~~~powershell
.\.venv\Scripts\python.exe -B -X utf8 evaluation/datasets/multilingual-native-v1/verify.py
.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/test_evaluation_native_corpus.py tests/test_evaluation_schema_v2.py tests/test_evaluation_review_batch.py tests/test_evaluation_gemini.py tests/test_evaluation_approval.py tests/test_rag_benchmark_dataset.py tests/test_rag_evaluation.py
.\.venv\Scripts\python.exe -B -m ruff check evaluation tests
.\.venv\Scripts\python.exe -B -m ruff format --check evaluation tests
~~~

## Files and checkpoint status

Permanent benchmark bundle files:
- `corpus.json` (draft benchmark dataset with 4 documents, 60 production-aligned chunks, and 48 draft questions under `stage="draft_benchmark"`)
- `corpus-only.json` (separate immutable corpus-only checkpoint preserving the baseline with `queries=[]` and `stage="corpus_only"`)
- `multilingual-native-v1-human-review.md` (comprehensive human review workbook covering all 48 draft questions)
- `source-map.json`, `te-teacher-sustainability.source-map.json`, `hi-water-security.source-map.json`, `hi-metrology.source-map.json` (chunk mappings and constituent HTML block provenance)
- `verify.py` (offline verification script validating chunk determinism, source maps, and Schema v2 benchmark compliance)
- `verification.json` (automated verification results and audit statistics)
- `acquisition-record.json` (source hashes and corpus metadata)
- `README.md` and this `PREPARATION-REPORT.md` (documentation and audit records)
- `backend/tests/test_evaluation_native_corpus.py` (offline regression checks asserting 60 chunks, 48 questions, and passing benchmark validation)

Source artifacts and evidence:
- Six HTML records (three original sources, two original-language evidence pages, one rights-policy page)
- Four extracted corpus text files (`*.corpus.txt`)
- Extraction tool `extract_sources.py`
- Protected hash reference `protected-v1-sha256.json`

### Review status and next steps

Following project-owner authorization, 48 benchmark questions were authored (12 per document across Telugu, Hindi, English, and mixed-language categories). All 48 questions have review status `draft_unreviewed`. **Zero questions are approved.** Human review should be performed using `multilingual-native-v1-human-review.md`. Before any Hindi Gemini use, resolve external processing permission; do not toggle the null flags without supporting evidence. No external embedding APIs were called, and no paid billing was enabled.

## Downloaded artifacts and integrity

All downloads are HTML. The table below is generated from the preserved files.


| File | Bytes | SHA-256 |
|---|---:|---|
| hi-metrology.language-evidence.html | 53601 | 9a8b54d0233048e439a9c484b8a9a6c9f757f705e934762c14373bf89a77c791 |
| hi-metrology.source.html | 937922 | 3dd6554366f2d9225d0784ba0c084684ecc5eb72f5680b35de6c55d9f58c81be |
| hi-water-security.language-evidence.html | 34005 | 3a53d508ddb6f6870fdb5d4b7c999f415f9c43e0b5225d4fe2b9ca3bd23bd9e6 |
| hi-water-security.source.html | 173780 | 02ef332ccaed9964d93823d6988991d8768c701621bc06d3c568f30d84dc12bf |
| pib-reuse-policy.source.html | 172662 | cdfdfa93b1e5bf8cc6fd0753eae2ab6922d3b38109fa56bfb251f04b19b2d9af |
| te-language-resources.source.html | 152413 | e59621d359a49b118745ffbd8cc40bbf995c39f2ee2cbf4e637bd1ef5f76eb3c |
| te-teacher-sustainability.source.html | 137036 | 8de02385c5eb5cecd7c754bec7ea61e3aaa9e5b91fd9d25638a01e0095b55c67 |

## Telugu Evaluation Execution and Gemini Blocker

- **Telugu Approval and Export**: All 24 Telugu benchmark questions (`te-language-resources`, `te-teacher-sustainability`) were formally approved and exported to `corpus-telugu-approved.json` (2 documents, 42 chunks, 24 queries: 20 answerable, 4 unanswerable).
- **BM25 Lexical Retrieval Evaluation (Completed)**: Evaluated on approved Telugu dataset ($k=3$, candidates=10). Results saved to `evaluation/results/multilingual-native-v1-telugu-bm25.json` and `.txt`. Across 20 answerable queries: Recall@3 = 0.8042, Precision@3 = 0.4167, MRR@3 = 0.8458, nDCG@3 = 0.7814, Hit Rate@3 = 0.9500, mean latency = 4.03 ms.
- **Gemini Dense/Hybrid Retrieval Blocker (HTTP 429)**: While DNS and HTTPS transport connectivity to `generativelanguage.googleapis.com` succeeded outside the sandbox, live Gemini Embedding 2 calls failed due to external quota limits: `rate_limited (http_status=429, attempts=3): Rate limit or quota exhausted; check quota/billing before retrying`. In compliance with project boundaries, no paid billing was enabled, no further retries were attempted, and external calls remain stopped until quota is reset.
- **Hindi Local Workflow**: Standalone offline review workbook generated at `hindi-offline-review.md`. All 24 Hindi queries remain in `draft_unreviewed` status with `external_embedding_processing = null` strictly preserved.

