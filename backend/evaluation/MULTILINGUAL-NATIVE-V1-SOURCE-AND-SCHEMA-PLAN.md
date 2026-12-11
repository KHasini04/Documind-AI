# multilingual-native-v1: source acquisition and schema design

Research date: 27 November 2026 (Asia/Kolkata).
Stage: research and design only. No source is admitted and no question is authored or approved.

## Decision

Create a separate schema-version-2 benchmark, preserving multilingual-realistic-v1 and all its releases. Do not yet acquire source files or author the 48 questions.

Four fully suitable sources have **not** been established. The earlier shortlist has material blockers: both Telugu PDFs have damaged extraction; their reproduction rights and original-language authorship need verification; the Hindi compost article has conditional licensing evidence rather than unrestricted permission; issue 99 could not be completely inspected. Alternatives were researched, but none resolves every admission requirement yet.

Prefer publisher-supplied Unicode text plus documented reuse permission over manually transcribing two complete magazines. Use complete, short articles as documents. Do not turn an arbitrary excerpt into an allegedly complete source.

## 1. Project inspection and preservation

Read the existing dataset loader, full validator, review/export workflow, runner and metrics. Current on-disk counts:

| Asset | Documents | Chunks | Questions | Status |
|---|---:|---:|---:|---|
| Original multilingual-realistic-v1.json | 12 | 48 | 72 | 72 human_reviewed |
| Review working JSON | 12 | 48 | 72 | 16 approved, 56 human_reviewed |
| Approved-16 export | 12 | 48 | 16 | 16 approved |

All twelve document language labels are English. The source corpus is explicitly fictional.

Current implementation facts:
- Full validation accepts schema_version 1 only and requires synthetic=true.
- Chunk IDs hash dataset version, document ID, ordinal and exact chunk text.
- Corpus references must resolve to sibling files in the dataset directory; offsets are Python string indices, not UTF-8 byte positions.
- Exact source slices, positive-grade IDs, evidence quotes and review attribution are validated.
- The structural loader permits relevance maps that are subsets of a document's chunk IDs. Version 2 should additionally require exhaustive judgments over its selected document's chunks.
- Official runner input requires approved dataset status and every question approved, before retrieval setup. Gemini mode rejects exploratory input.
- Export retains all documents, keeps the version, selects approved questions only, and exclusively creates a new sibling file.
- The fixed 13-decision workflow is pinned to its historical batch and original checksum. Leave it unchanged.
- Existing metrics already exclude no-evidence questions from answerable metric means.
- Existing summaries have overall, query-language and category groups; document-language pairs are absent.

Git status could not be obtained because this directory is not a Git repository. No repository was initialized. File hashes were captured instead. The requested Markdown report is the only intended new file; “no project files modified” means no pre-existing file was changed, not that no deliverable was created.

## 2. Source research: evidence and limitations

“Verified” below means supported by the inspected publication, publisher page or policy. “Unresolved” is not a negative claim about the publisher: it means the evidence does not establish the required fact.

No PDFs/HTML snapshots were downloaded into the project or otherwise saved as source assets. Browser/search representations of public pages were inspected. PDF screenshots were attempted remotely but failed with cache errors, so visual fidelity has not been established.

### Primary candidates

| Candidate and exact identifiable title | Attribution and date | Language/origin assessment | Publication provenance |
|---|---|---|---|
| T1: వ్యవసాయం, June 2023 issue | ANGRAU publisher-hosted issue; individual article author not selected/verified. Issue month is the proposed bibliographic date; do not infer a publication day from the PDF filename. | Telugu publication supported by publisher metadata/indexed title. Native authorship of any selected article remains unverified; script alone is insufficient. | Publisher-hosted issue, not proof every article is an original contribution. Article-level title/byline and any reprint notice must be inspected. [T1] |
| T2: వ్యవసాయం, February 2022 issue | ANGRAU; article author not selected/verified. The extracted issue marker identifies February 2022; exact first-publication day unknown. | Telugu issue, but original language of a particular article is unresolved. | Publisher-hosted issue. Original versus reprinted article status not established. [T2] |
| H1: केंचुवा खाद - वर्मी कम्पोस्ट | Page credits बाबूलाल तिवारी/ के.के.मिश्रा; hosted by Hindi India Water Portal. Displayed publication date 12 March 2014; do not interpret this automatically as first publication or invent its timezone. | Readable Hindi prose. No inspected statement proves Hindi was the original composition language. | Portal publication verified; original contribution versus republication/upstream source remains unresolved. [H1] |
| H2: विज्ञान गरिमा सिंधु, अंक 99 | Commission for Scientific and Technical Terminology (CSTT), Ministry of Education, official hosting. Individual authors and article title unverified. | Indexed Hindi editorial says the issue communicates scientific information in Hindi. That does not prove the origin of each article. | Official issue URL found, but retrieval timed out; original issue date and article-level republication status unresolved. Do not treat the indexed filename “2022-04-26 (3).pdf” as its publication date. [H2] |

The magazine titles above are exact identifiable publication titles, not invented article titles. Selecting a specific article, author and complete boundaries remains a required task. An issue number or broad topic is not yet a final benchmark document.

### Rights, storage, extraction and usefulness

| Candidate | Rights / redistribution / local benchmark copy | Extraction and boundaries | Content and overlap / recommendation |
|---|---|---|---|
| T1 | No applicable permission or licence established. Both text redistribution and persistent local benchmark storage remain uncleared. | Web parser reports 44 pages; extracted text contains extensive legacy-font-like symbols. Screenshot inspection failed. Complete article boundaries and printed/PDF page mapping unverified. | Promising procedural/numerical coverage, but no question quota certified. Prefer clean publisher text; otherwise defer pending a transcription pilot and permission. |
| T2 | No applicable permission or licence established; same storage and redistribution hold. | Also 44 pages and similarly garbled extraction. It is not a clean replacement for T1. | Same publisher/domain introduces overlap risk. Choose a different complete article only after comparing content; no duplication percentage measured. |
| H1 | IWP terms license contributor User Content under CC BY-NC-SA 2.5 IN. Confirm applicability to this Hindi article and permitted intended use. Do not assume commercial permission. Local copying/redistribution may be allowed under the applicable licence, but are not treated as cleared here. | Readable Unicode HTML with numbered sections, no PDF/OCR needed. Preserve article body, not menus/related items. Whole-body boundary and completeness need final review. | Good procedural and numerical potential. No certified unanswerable questions yet. Retain as a conditional candidate. |
| H2 | No issue-specific licence or applicable reproduction permission established. CSTT copyright-policy URL was inaccessible. Another government department's policy is not transferable. Storage and redistribution uncleared. | Indexed Hindi snippets suggest some readable text, but complete fetch timed out twice. Cannot certify page count, tables, exact article title/byline or scan quality. | A science article could diversify topics; compost-related content would overlap H1. Hold pending full metadata, rights and complete text inspection. |

IWP policy is evidence, not a blanket clearance: its contributor licence has attribution, noncommercial and share-alike conditions; portal content outside that definition has separate ownership terms. It also restricts crawling/data harvesting. A future acquisition must use a permitted method rather than an automated scrape. Establish article applicability and intended-use compatibility first. No permission request was sent. [P1, P2]

### June 2023 transcription decision

The observed failure is text extraction, not proof that the visual PDF is illegible. Remote screenshot attempts did not succeed. Therefore neither “OCR will work” nor “manual transcription is impossible” is justified.

After permission and separate acquisition authorization:
1. Identify one complete short article and its author; obtain a publisher Unicode original if possible.
2. Visually inspect its entire page range.
3. Pilot a representative page with headings, body text, numerals and any table.
4. Compare every character with the visible original, using a fluent Telugu reviewer; independently recheck quantities, units, negation and conjuncts.
5. Record each transcription correction with before/after text, source locator, reason and actual reviewer/time.
6. Reject or replace the article if any material text remains uncertain. Do not guess legacy-font mappings, silently repair the source, or count OCR output as reviewed.

No OCR, transcription or local extraction test was run in this stage. The February issue has the same observed extraction problem, so switching between these two issues alone is not a solution.

### Alternatives investigated

| Alternative | Findings | Admission decision |
|---|---|---|
| Telugu: ప్రధాన పంటల సాగు - ముఖ్య సూచనలు, Vikaspedia | Indexed Telugu title and crop-advice text exist; direct page returned no readable body. Author, first-publication date and upstream/original-language evidence are unresolved. Portal policy search evidence requires permission and excludes third-party material from blanket permission. [T3, P3] | Potential Unicode alternative to ANGRAU, not cleared. Likely agricultural overlap; exact completeness and duplication need review. Storage/redistribution permission not established. |
| Hindi: alternative titled वर्मीकम्पोस्ट के लिए केचुओं का महत्व, कैसे दें केंचुओं को भोजन? | Hindi India Water Portal page, displayed 19 March 2018. Author field is blank; original date/language and upstream provenance unknown. Readable, longer HTML article. Same conditional IWP terms. [H3] | Do not select alongside H1: substantial thematic overlap, although verbatim overlap is not measured. Contains awkward/repeated nutrient labels requiring semantic review. It does not solve rights/origin blockers. |
| Telugu literary research: గురజాడ ‘దిద్దుబాటు’ - శ్రీశ్రీ ‘ఆనంద మందిరం’ కథలు: తులనాత్మక పరిశీలన (indexed title; exact full title must be rechecked) | Auchithyam August 2026 article URL was located; direct fetch failed. Byline, exact publication date and applicable rights could not be verified. [T4] | A different domain worth investigating, but not a selected source. Original-language and quotation rights would need review; quoted stories may have separate rights. |

These are replacement leads, not four admitted sources. Do not solve a quota by relabelling an English translation, adding unverified permission, or selecting duplicate articles.

### Source links

- [T1: ANGRAU June 2023 issue](https://angrau.ac.in/downloads/Publications/Book_Vyavasayam%20June_31-5-23_compressed.pdf)
- [T2: ANGRAU February 2022 issue](https://angrau.ac.in/downloads/Publications/2%20Feb%20Book%202022.pdf)
- [H1: Hindi compost article](https://hindi.indiawaterportal.org/agriculture/kaencauvaa-khaada-varamai-kamapaosata)
- [H2: CSTT विज्ञान गरिमा सिंधु issue 99](https://cstt.education.gov.in/sites/default/files/vigyan-garima-sindhu-no.99.pdf)
- [P1: India Water Portal terms, especially II.A.3 and IV.3](https://www.indiawaterportal.org/terms-of-use)
- [P2: CC BY-NC-SA 2.5 India licence referenced by IWP](https://creativecommons.org/licenses/by-nc-sa/2.5/in/)
- [T3: Telugu crop-advice candidate](https://te.vikaspedia.in/viewcontent/agriculture/c2ac02c1f-c38c3ec17c41-c2ec30c3fc2fc41-c2fc3ec1cc2ec3ec28c4dc2f-c2ac26c4dc27c24c41c32c41/c2ac02c1fc32-c38c3ec17c41-1/c2ac4dc30c27c3ec28-c2ac02c1fc32-c38c3ec17c41-c2ec41c16c4dc2f-c38c42c1ac28c32c41?lgn=te)
- [P3: Vikaspedia portal policy, indexed permission conditions](https://gu.vikaspedia.in/policy)
- [H3: Longer Hindi compost alternative](https://hindi.indiawaterportal.org/agriculture/varamai-kamapaosata-vermicompost)
- [T4: Auchithyam alternative lead](https://www.auchithyam.com/2026/aug_2026/full_papers/august26_04.php)
- [CSTT policy URL attempted; not successfully inspected](https://cstt.education.gov.in/copyright-policy)

Links document research leads and observed evidence; their presence is not proof of licence clearance. Search crawl dates are not publication dates.

## 3. Source admission checklist

A candidate remains outside the benchmark until all applicable checks pass:

- Identify exact article title, complete boundaries, publisher and author(s), or explicitly record unknown authorship with an explanation.
- Verify original Telugu/Hindi composition using publisher/author statements, edition information or comparable evidence. A script detector is only a warning tool. Unknown original language blocks native-source admission.
- Record original publication/republication relationship and upstream URL where known; never fabricate dates.
- Establish permission for local storage, redistribution of text/evidence, transcription/normalization, and the intended benchmark use. Identify third-party exclusions. Before later Gemini use, also verify that external processing is compatible with the permission.
- Record licence or permission evidence, scope, attribution requirements and actual reviewer. Prefer permissive sources; do not presume DocuMind's use qualifies as noncommercial.
- Obtain separate approval before contacting publishers or downloading source assets.
- Preserve authorized source bytes and checksums; freeze a UTF-8 corpus representation and its checksum.
- Verify all text and tables, page mappings and source spans. Record OCR corrections; reject unresolved characters/numbers.
- Preserve complete selected article content, including qualifications, footnotes and tables needed for understanding.
- Check topical and textual overlap, reprints and translated equivalents across selected documents.
- Verify enough distinct grounded facts for questions without forcing the planned count.
- For each future unanswerable item, inspect the entire selected document for direct and inferential support.
- Keep source admission separate from question approval. Source clearance never approves questions.

## 4. Proposed schema version 2

Use dataset version multilingual-native-v1, schema_version 2, and the existing 0/1/2 grade scale. Keep existing document/chunk/query keys where their meanings remain valid. No migration of version-1 assets.

The following is an illustrative metadata skeleton, NOT an admitted document, benchmark fixture, or claim of permission. Null fields show unresolved information; it intentionally cannot pass release admission. Placeholder strings must never be used as real hashes or evidence.

```json
{
  "schema_version": 2,
  "version": "multilingual-native-v1",
  "label_status": "draft_unreviewed",
  "pipeline_version": "benchmark-v1",
  "grade_scale": {
    "0": "irrelevant",
    "1": "partially relevant",
    "2": "highly relevant"
  },
  "documents": [{
    "id": "<new-stable-document-id>",
    "title": "<verified-title>",
    "language": "te",
    "synthetic": false,
    "original_language": null,
    "language_verification": {
      "status": "unverified",
      "basis": null,
      "evidence_url": null,
      "reviewer": null,
      "verified_at": null
    },
    "publication": {
      "authors": [],
      "authorship_note": "Not yet verified",
      "publisher": null,
      "publication_date": null,
      "publication_date_precision": null,
      "displayed_publication_date": null,
      "edition": null,
      "publication_kind": "unknown",
      "source_url": null,
      "upstream_url": null
    },
    "rights": {
      "status": "unresolved",
      "rights_holder": null,
      "license_id": null,
      "license_url": null,
      "policy_url": null,
      "permission_reference": null,
      "allowed_uses": {
        "local_storage": null,
        "text_redistribution": null,
        "transcription": null,
        "external_embedding_processing": null
      },
      "conditions": [],
      "evidence": [],
      "reviewer": null,
      "verified_at": null
    },
    "source_artifact": {
      "local_file": null,
      "media_type": null,
      "sha256": null,
      "acquired_at": null
    },
    "scope": {
      "kind": "complete_article",
      "pdf_page_start": null,
      "pdf_page_end": null,
      "printed_page_labels": [],
      "html_locator": null,
      "start_anchor": null,
      "end_anchor": null,
      "exclusions": []
    },
    "corpus": {
      "path": "<new-sibling-corpus-file.md>",
      "sha256": null,
      "encoding": "utf-8",
      "newline": "LF",
      "unicode_normalization": "none",
      "offset_unit": "unicode_code_point",
      "document_start": null,
      "document_end": null
    },
    "extraction": {
      "method": null,
      "tool": null,
      "tool_version": null,
      "verified": false,
      "reviewer": null,
      "verified_at": null,
      "correction_history": []
    },
    "chunks": []
  }],
  "queries": []
}
```

### Field semantics and integrity rules

- language is the stored document's language; original_language is its verified composition language. For this native release, both must be te or hi and agree. Translated/unknown-origin texts are excluded, not renamed.
- Date precision is day/month/year. Unknown dates stay null; a known month must not become a fabricated first-of-month date. Acquisition/review times use actual timezone-aware ISO 8601 timestamps.
- publication_kind distinguishes original, republication, and unknown. A republication can qualify only with verified upstream provenance, original language and reuse rights.
- Rights booleans are tri-state: true, false, null. Null is not permission. Admission requires local_storage, text_redistribution and any transformation actually used to be explicitly supported. Future Gemini use also requires external processing clearance.
- Source-artifact SHA-256 hashes exact authorized PDF/HTML bytes. Corpus SHA-256 hashes the exact frozen UTF-8 file bytes. For a shared corpus file, document_start/end identifies the complete article; do not call a section hash a file hash.
- Keep corpus references as sibling files; reject absolute paths, traversal and symlink escapes. Store future source snapshots in the same controlled directory or introduce a separately specified safe asset root; do not weaken existing path confinement.
- PDF page positions are one-based physical pages; printed page labels are separate strings. HTML has no invented page numbers.
- Freeze newline policy before offsets are calculated. Offsets are half-open Unicode code-point intervals [start,end), not bytes, UTF-16 units or grapheme clusters. Do not normalize after hashing.
- Retain chunk id, label, text, ordinal, source_kind, source_index, page_number and source_ref. Add source page-range/HTML-locator mapping only when needed; keep paragraph/table kinds initially.
- Every chunk's exact corpus slice must match its text and fall inside its document boundary. Record page-level mapping for multi-page chunks rather than inventing a single complete page reference.
- Keep the existing content-ID algorithm for the new dataset version; never recompute existing v1 IDs.
- Correction events should contain source locator, before/after transcription, reason, reviewer/time and input/output text hashes. Correcting OCR is different from changing an author's original claim; the latter must not occur.
- Source admission validation may operate on a metadata proposal before questions exist. Full benchmark validation must retain its nonempty-query requirement. No placeholder questions or grades to bypass it.

Future query records retain existing language/category/document_id/relevance/evidence/no_evidence/review structures. Add language_components for mixed queries and optionally a reviewed reference-answer field plus rationale. The reference answer is audit metadata and must never be used by retrieval. Do not generate any such records now.

Document language and query/document pair are derived from document_id, not duplicated editable labels in the source query. This prevents mismatches. Result rows can record the derived values for reproducibility.

## 5. Backward compatibility and eventual file changes

| File under backend | Proposed future change |
|---|---|
| evaluation/dataset.py | Preserve shared ID/scope checks and legacy exploratory fixture support. Add version-2 structural checks, exhaustive candidate judgments, languages and metadata typing without making new requirements apply to v1. |
| evaluation/validate_benchmark.py | Dispatch explicitly by schema version. Keep v1 synthetic/title and all existing rules unchanged. Add v2 provenance, rights, source/corpus integrity and full-document scope checks; reject unknown versions. Validate metadata only through a separate non-evaluating entry point if needed. Never fetch a URL during validation. |
| evaluation/runner.py | Continue full validation and approved-only enforcement. Add derived document_language, language_components, answerability and returned counts to result rows, plus result schema version and richer summaries. Preserve provider/model/dimension/distance and retrieval behaviour. |
| evaluation/metrics.py | Preserve existing metrics and null semantics. Add explicit answerable/unanswerable denominators and outcome measures; new grouping dimensions must not mix populations. Version result format or expose additive reporting so legacy fixtures are supported. |
| evaluation/export_approved.py | Existing deep-copy/sibling export design should retain new metadata; compatibility tests first. Change only if v2 dispatch requires it. |
| evaluation/APPROVAL-WORKFLOW.md and README.md | Document native-source admission, separate rights versus question review, schema versions, pair grouping and raw no-evidence behaviour. |
| tests/test_rag_benchmark_dataset.py, tests/test_rag_evaluation.py, tests/test_evaluation_approval.py, tests/test_evaluation_gemini.py | Add isolated fixtures for real-source metadata, Unicode offsets, rights holds, pairs, null denominators and approved-only export. Mock embeddings only. |
| New source-validation test module, if useful | Focused v2 admission/metadata tests without copyrighted fixtures. |

Do not change evaluation/review.py's fixed 13-decision implementation. Reuse existing documented human approval/history conventions for new questions. Original metadata and decisions remain immutable in preserved snapshots; correction history is append-only in a separate working copy.

Future new assets, only after separate authorization: multilingual-native-v1 source manifest, rights evidence/attributions, permitted source snapshots, corpus files, draft dataset and human-review workbook. Later approved exports and results must have new filenames. Do not change multilingual-realistic-v1 or merge new documents into its exports.

## 6. Future question coverage

The target is four admitted documents, two Telugu and two Hindi. Per document: 2 answerable + 1 unanswerable question in each query language, totaling 12.

| Query language | Answerable | Unanswerable | Total |
|---|---:|---:|---:|
| English | 8 | 4 | 12 |
| Telugu | 8 | 4 | 12 |
| Hindi | 8 | 4 | 12 |
| Mixed | 8 | 4 | 12 |
| Total | 32 | 16 | 48 |

Each of the eight query-language/document-language pairs therefore targets 4 answerable + 2 unanswerable questions, six per pair. te->te and hi->hi measure same-language retrieval; en->te, en->hi, te->hi and hi->te measure cross-language retrieval. Mixed queries must disclose their components; they are not automatically classified as entirely same-language or cross-language.

Author questions directly from source content, preserving quantities, units and conditions. Include different facts rather than just four translations of the same question. If translations are intentionally paired, record a shared question-family ID and do not treat them as independent evidence in later statistical analysis.

For no-evidence items, absence is scoped to the whole selected article, not the web, another document, or one chunk. An explicit negative answer is answerable. An answer inferred by combining supported facts is not absent. Topic similarity alone cannot earn positive relevance. Preserve all-zero metric grades and empty expected IDs; contextual abstention judgments stay separate.

All questions begin draft_unreviewed with no invented reviewer/time. Fluent review, evidence adjudication and explicit owner approval remain necessary. Fewer well-supported questions are better than forcing 48. No questions, answers or grade arrays were created in this stage.

## 7. Evaluation design

Let L be the deduplicated returned candidate list, T its first K entries, R the positive-grade chunk set, A the answerable questions and U the unanswerable questions. Existing metrics retain their exact meanings:

| Measure | Definition and population |
|---|---|
| Recall@K | Number of relevant chunks in T divided by the size of R; macro mean over A |
| Precision@K | Number of relevant chunks in T divided by K, even for a short list; macro mean over A |
| MRR | Reciprocal first positive rank in L, or 0; mean over A. Not silently renamed MRR@K. |
| nDCG@K | DCG using gain 2^grade-1 and log2(rank+1), divided by ideal DCG; mean over A |
| Hit rate@K | Fraction of A with at least one positive chunk in T |
| Answerable empty-result rate | Fraction of A with L empty |
| Unanswerable empty-result accuracy | Fraction of U with L empty; retains existing empty_accuracy |
| Unanswerable nonempty-result rate | Fraction of U with L nonempty; complement of empty accuracy |
| Returned-chunk count | Count of unique IDs in L; report mean and distribution for U, plus top-K count separately |

All five relevance metrics stay null on U, not zero and not perfect scores. No-evidence metrics stay null on A. A group with no applicable questions gets null and denominator 0, never a fabricated number. Every summary shows total, answerable and unanswerable counts, plus failures if execution failed. Provider failure must not count as a successful empty result; preserve abort/error semantics.

Group per method by query language, document language, their ordered pair, category and answerability; additionally expose answerability breakdowns inside each group. Keep the existing no_evidence category convention. Optional secondary category tags can describe missing numerical/condition evidence without breaking that invariant. Macro averages remain per question; do not average group means to obtain overall scores.

Dense nearest-neighbour retrieval has no abstention threshold. It can return unrelated nearest chunks from a nonempty document; hybrid can inherit them. Report the resulting no-evidence rates honestly. Do not filter using gold labels, choose cutoffs from these test judgments, introduce thresholds, or change cosine/BM25/RRF behaviour. Empty-result accuracy is an outcome of retrieval, not a claim about answer-generation safety.

Record dataset/source/corpus hashes, schema versions, model, dimensions, provider mode, K/candidate limits, RRF constant and timestamps. Keep simulated and live embedding modes distinct. No live calls are authorized in this stage.

## 8. Verification plan for a later implementation

- Existing v1 assets remain byte-identical and retain exact IDs, judgments, approvals and validation outcomes.
- Existing fixed-batch tests remain untouched in meaning; no attempt to rerun its historical write.
- v2 rejects synthetic mislabelling, unsupported versions, missing rights evidence, invalid original language and unverified source admission.
- Exercise path traversal/symlink escape, wrong hashes, out-of-document spans, wrong offsets after newline/Unicode changes and invalid page mappings.
- Verify Telugu combining marks, Hindi matras/conjuncts and mixed queries round-trip without normalization drift.
- Test complete positive evidence, all-zero no-evidence judgments, contextual-only evidence and empty candidate lists.
- Test group denominators, pair derivation, null metrics and duplicate-ID counts with hand-calculated fixtures.
- Verify exporter retains provenance/history and excludes every unapproved question.
- Use synthetic test text, temporary files and mocked embedding responses; no acquired source fixtures or live Gemini requirement.
- Run relevant existing tests and Ruff only after code changes are separately approved; none was needed or run for this document-only task.

## 9. Risks, dependencies and next steps

Unresolved: four admitted sources, article-level authorship/original-language evidence, permitted redistribution and storage, complete article boundaries, visual PDF/transcription quality, and balanced topical coverage. A licence for noncommercial contributor content may not match product-oriented or external-provider use. Do not resolve that uncertainty by assertion.

The current shortlist is agriculture-heavy. Even four admitted documents would be a pilot, not broad real-world validation. Avoid duplicate/reprinted articles and keep source-related question families together in any future tuning/test split. Historical technical advice should be evaluated as source content, not presented as current practical guidance.

Recommended sequence:
1. Owner reviews this proposal and selects a reuse policy: preferably permissive, attributable sources compatible with intended redistribution and later processing.
2. With explicit permission to contact publishers, request two complete original Telugu Unicode articles and one suitable original Hindi science article, including written reuse scope and author/edition details. No messages have been sent.
3. Clarify H1's contributor licence applicability, original-language provenance and intended-use scope with its publisher/rightsholder; otherwise replace it.
4. Admit exactly two Telugu and two Hindi documents only when the checklist is complete. If no acceptable sources emerge, report the shortfall instead of importing uncleared material.
5. After separate approval, implement schema-v2 validation/reporting with temporary synthetic tests, preserving v1.
6. Only after acquisition authorization and rights clearance, acquire permitted snapshots, verify transcription and freeze checksums.
7. Then author draft questions, obtain fluent human review, and record explicit decisions. Do not preapprove the planned counts.
8. Later, export approved-only data to new files. Any live Gemini run requires separate approval and compatible permissions; no evaluation is part of this stage.

## 10. Stage-1 completion record

Only this new Markdown report is authorized for creation. No existing project file is intentionally modified. No source documents, benchmark assets, questions, approvals, exports or evaluation results are created. No Gemini calls, provider tests, billing actions, database operations, migrations or retrieval runs occurred.

Before saving, baseline SHA-256 values were captured for all 34 existing evaluation files (including existing cache files) and five related test files. The save operation must verify all 39 hashes before and after exclusive creation. Existing datasets, corpus, workbook, backup, approved exports and result files are included. This is targeted integrity verification, not a claim that every unrelated workspace file was inventoried.

Implementation remains awaiting the project owner's approval.
