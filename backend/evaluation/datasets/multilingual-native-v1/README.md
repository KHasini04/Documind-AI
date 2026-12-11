# Current checkpoint

Phase 5 core retrieval implementation is complete. Four local corpus documents are present: 2 Telugu, 2 Hindi, and 60 production-aligned chunks.

- **Telugu Benchmark Subset**: 2 documents (`te-language-resources`, `te-teacher-sustainability`), 42 chunks, and 24 questions approved under AI-assisted review with user authorization. Exported to `corpus-telugu-approved.json`. Official BM25 lexical evaluation completed (Recall@3 = 0.8042, Precision@3 = 0.4167, MRR@3 = 0.8458, nDCG@3 = 0.7814, Hit Rate@3 = 0.9500). Real Gemini Dense and Hybrid evaluation are deferred due to external API quota exhaustion (HTTP 429).
- **Hindi Benchmark Subset**: 2 documents (`hi-water-security`, `hi-metrology`), 18 chunks, and 24 questions. Hindi human review and offline evaluation are deferred. External embedding processing permission remains unresolved (`external_embedding_processing = null`), and all Hindi content remains strictly local.
- **Dataset Label Status**: Working dataset `corpus.json` is in `mixed_review` (24 approved Telugu questions, 24 draft Hindi questions). All 60 chunks and 16 legacy v1 protected assets remain bit-for-bit unchanged. Full multilingual retrieval evaluation completion is deferred until Gemini quota and Hindi permissions are resolved.

Production-aligned segmentation uses the unchanged production chunker `chunk_document_segments()` with `chunk_size=1200` grapheme clusters, `chunk_overlap=160`, and `pipeline_version=chunk-v1`. Full traceability to constituent HTML blocks is preserved in the updated source maps. Human review documentation is compiled in `multilingual-native-v1-human-review.md` and `hindi-offline-review.md`. See PREPARATION-REPORT.md and verification.json for current verification.

The historical one-document acquisition report below is retained unchanged; its counts and open-source slots describe the previous checkpoint.

---

# multilingual-native-v1 — partial corpus preparation

Status: **INCOMPLETE — corpus preparation only; not a benchmark release.**
One replacement Telugu article is admitted. No Hindi document is admitted.
There are 107 paragraph/list-item chunks and zero questions. No question approvals,
retrieval evaluations, Gemini calls, billing changes or database migrations occurred.

## Checkpoint inspection

No native-source bundle or downloaded source files existed under evaluation/datasets
when this task resumed. The earlier source inspections had not saved artifacts.
The active C:\Projects\DocumindAI directory has no Git repository; git status/diff
could not provide a change history. Git was not initialized. Sixteen existing
dataset/result files were protected using SHA-256 before acquisition.

## Original shortlist decisions

FAIL below means **not admitted in this attempt**, not a finding of unlawful
publication or a rejection of a benchmark question.

| Candidate | Verified publication facts | Admission result and blocker |
|---|---|---|
| తెలుగు పర్యావరణ నవలలు: విమర్శనాత్మక పరిశీలన | మోటూరి హిమబిందు and డా. దార్ల వెంకటేశ్వరరావు; AUCHITHYAM; 2026-06-01; Telugu research article, readable publisher HTML | FAIL / HOLD. Its article page carries the journal CC BY 4.0 notice, but it includes attributed quotations from modern novels and theorists, including Naess and Mies/Shiva. Their separate redistribution/processing rights have not been established. No blanket CC claim was made for those quotations. |
| బెల్లంకొండ లక్ష్మణసూరి ‘వాసంతసమీరం’ పద్యకవిత్వం: పరిశీలన | డా. పులవర్తి పైడిరాజు; AUCHITHYAM; 2025-01-01; readable Telugu HTML | FAIL / HOLD. Substantial quoted poetry and quoted critical prose are integral to the article. The journal footer licence does not establish that the poet's material is separately cleared. Author contact and family-biographical details also need input-scope review. |
| शोध संदर्भ प्रस्तुतिकरण का "हिंदी शोधार्थी संघ प्रारूप" (HSS format) | कृष्ण कुमार 'कनक'; St John's College, Agra / SJJLR; article landing date 2026-10-01; PDF says available online 2026-08-15 | FAIL / HOLD. Full-text access was resolved: the viewer uses a JavaScript PDF URL, and the 13-page PDF was inspected in memory. PyMuPDF extraction systematically substitutes Hindi characters and separates letters, even with zero U+FFFD characters. No guessed repairs were made. Article-specific CC BY 4.0 is explicit; general Hindi terms mention BY-NC, and the publication dates conflict. |
| अम्बेडकर और समानांतर सिनेमा: कितने दूर कितने पास | Ashutosh Kumar Rai and Priyanka Singh; ShodhKosh; 2024-06-30; DOI 10.29121/shodhkosh.v5.i1.2024.991; seven PDF pages, printed 582–588 | FAIL / HOLD. Article-specific CC BY 4.0 is explicit. Web PDF extraction has widespread replacement characters and collapsed word boundaries. A faithful complete Unicode version has not been obtained. It also contains attributed quotations requiring a separate material-scope decision. |

The Telugu originals are native-language research presentations, not articles we
translated. That supports provenance but is not independent author confirmation.
The Hindi publications identify original research and Hindi main text with English
abstracts; publication metadata alone does not establish the authors' drafting
history. None of these four originals was saved into the admitted bundle.

### Exact source and rights evidence URLs

- Telugu environmental novels:
  https://www.auchithyam.com/2026/jun_2026/full_papers/june26_01.php
- Telugu poetry:
  https://www.auchithyam.com/2025/jan_2025/full_papers/january25_06.php
- HSS article and article-specific licence:
  https://sjcagrapublications.com/journal/article/view/13
- HSS complete PDF (inspected in memory, not retained):
  https://sjcagrapublications.com/journal/article/download/13/12/44
- SJJLR general Hindi terms:
  https://sjcagrapublications.com/journal/niyam-evam-sharten
- Ambedkar article and article-specific licence:
  https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/view/991
- Ambedkar PDF:
  https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/download/991/3326/21220
- CC BY 4.0 conditions:
  https://creativecommons.org/licenses/by/4.0/

## Admitted replacement — PASS for corpus preparation

**అంతర్జాలంలో తెలుగు భాషానిధులు, సాంకేతికవనరులు**

Author: డా. మోదుగు కాశీంబాబు (Dr. Modugu Kasimbabu).
Publisher: AUCHITHYAM, Volume 06, Issue 04, April 2025.
Publication date: 2025-04-01. ISSN: 2583-4797.
Source and licence-bearing article page:
https://www.auchithyam.com/2025/apr_2025/full_papers/april25_03.php

The bylined Telugu survey describes how the author prepared it from online
language-resource information. The page records submission, acceptance and publication
dates, credits no translator, and carries the journal CC BY 4.0 notice.
This supports original Telugu composition; it is an automated source-evidence
assessment, not independent author certification or human benchmark approval.

The article body contains its abstract, keywords, sections 1–9, footnotes and
bibliography. No embedded images, blockquotes or marked long literary quotations
were found in this body. Named websites and bibliography entries are citations:
their content or datasets were not acquired and are not covered by this admission.
The article's claims/numbers are preserved as published, not independently validated
as current facts. Future questions must distinguish "according to this article"
from claims about today's systems.

CC BY 4.0 permits sharing/adaptation of the licensed article prose with attribution,
a licence link and a change notice, without implying endorsement. This is not a
blanket permission over website graphics, linked corpora, cited books or unrelated
third-party material. Licence conditions are also recorded in corpus.json.

### Other replacement research reused

- Hindi: **भारतीय संस्कृति के संवर्धन में लोककलाओं का अवदान**,
  Dr. Mantosh Yadav and Dr. Stuti Pandey, ShodhKosh, 2024-06-21,
  DOI 10.29121/shodhkosh.v5.i1.2024.1059.
  Article-specific CC BY 4.0 and a complete readable publisher HTML representation
  were located, but direct acquisition returned HTTP 403 on both publisher host
  variants. Not downloaded or admitted; images/third-party scope and exact downloaded
  bytes still require inspection.
  https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/view/1059
  https://www.granthaalayahpublication.org/Arts-Journal/ShodhKosh/article/download/1059/953?inline=1
- Telugu: **అంతర్జాల తెలుగు భాషాసాహిత్యవికాసం: వికీపీడియా పాత్ర**,
  https://www.auchithyam.com/2025/sep_2025/full_papers/september25_03.php
  was inspected previously but not admitted. Its discussion gives both 2005 and
  2003 for the Wikimedia Foundation's establishment, and borrowed-content scope
  needs review. This is not a verified second replacement.
- No distinct second Hindi replacement has passed the complete admission gate.
  An additional discovered publisher HTML lead was inaccessible; it was not used
  to fill a slot or presented as verified.

## Saved files and extraction

| File | Purpose |
|---|---|
| te-language-resources.source.html | Exact downloaded response body, 152413 bytes; preserved unchanged. |
| te-language-resources.corpus.txt | UTF-8 LF article-body text; no Unicode normalization, spelling or numerical corrections. |
| corpus.json | V2 document metadata, 107 deterministic chunks, empty queries, stage corpus_only_incomplete. |
| source-map.json | Each chunk's corpus offsets and original decoded-HTML element offsets/tag, with exact extracted text. |
| protected-v1-sha256.json | Sixteen pre-acquisition protected hashes. |
| verify.py | Read-only, network-free corpus reproduction and integrity verifier. |
| verification.json | Corpus-only check results, counts and limitations. |
| README.md | This admission/extraction/verification record. |

Source SHA-256:
e59621d359a49b118745ffbd8cc40bbf995c39f2ee2cbf4e637bd1ef5f76eb3c

Extraction uses the complete div#article_body. Paragraph/list-item order is retained.
HTML entities become their Unicode characters; br becomes LF; CRLF/CR become LF;
only outer block whitespace is trimmed. Blocks are joined with two LF characters.
All these formatting transformations are explicit. There are no invented page numbers:
this is an HTML source, so page_number is null. Source indices are one-based block indices.

The source map uses half-open Python Unicode-code-point offsets, separately for
original decoded HTML and extracted corpus. Each chunk ID hashes dataset version,
document ID, ordinal and exact text using the unchanged benchmark convention.

Author contact details, portrait references, navigation and publisher notices lie
outside article_body and are absent from corpus/chunks. No linked image files were
downloaded. The original HTML still preserves the publisher page, including its
contact block: **it is archival only, not eligible Gemini input**. Only the admitted
chunks are intended as future inputs. Email/Indian-phone pattern scans passed, but
a pattern scan is not a universal personal-data detector.

## Verification actually performed

- Existing schema_v2.validate_document: PASS on the admitted document.
- Raw source SHA-256 and corpus SHA-256: PASS.
- Re-extraction from preserved HTML equals corpus bytes: PASS.
- All 107 chunk IDs, source indices, corpus spans and original HTML block mappings: PASS.
- UTF-8, no U+FFFD/NUL, LF policy and Telugu script presence: PASS.
- V2 language/provenance/licence metadata: PASS structurally. Source-based judgments
  remain distinct from independently verified human clearance.
- Protected v1 assets: 16/16 SHA-256 matches.
- Relevant evaluation/benchmark tests: 168 passed, 0 skipped, 143 warnings.
  Warnings are Chroma legacy embedding-function configuration deprecations.
  Tests use temporary fixtures/mocked Gemini; this is not live evaluation.
- Ruff lint over evaluation and tests: PASS.
- Ruff formatting over evaluation and tests: PASS, 42 files already formatted.

**Full benchmark validation did not pass and is not claimed.** Its deliberate
zero-question rejection is "Dataset must contain queries". The verifier confirms
that behavior; it does not bypass the approval gate, insert dummy questions or
change the full validator.

Reproduce corpus-only checks from the backend directory:

~~~powershell
.\.venv\Scripts\python.exe -B evaluation/datasets/multilingual-native-v1/verify.py
~~~

## Remaining blockers before question creation

1. Fill the remaining Telugu slot and both Hindi slots with admitted, distinct,
   complete, faithfully extracted sources. This bundle is not yet multilingual.
2. Resolve quotation/poetry rights or agree on explicitly scoped exclusions for
   the original Telugu candidates; no third-party permissions were assumed.
3. Obtain usable Hindi originals/Unicode text, resolve the HSS date/licence
   discrepancies, or complete replacement acquisition. No publisher was contacted.
4. Human-check native-language provenance, source fidelity, material scope and
   any source-internal factual ambiguities before designing questions.
5. Retain these immutable originals/maps. Question creation and later approval
   require the project owner's next explicit authorization.

No existing project file, v1 decision, approved export or saved result was changed.
Only this new corpus directory was created. No production/retrieval/schema module
was modified, and no dependency was added.
