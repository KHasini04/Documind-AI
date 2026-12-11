# Gemini approved-16 retrieval analysis

## Findings

Dense retrieval has the strongest graded ranking in this saved run. Dense and hybrid tie on Recall@3 (1.0000), Precision@3 (0.6667), and MRR (1.0000). Dense's nDCG@3 is 0.9866 versus hybrid's 0.9671, a difference of 0.0195. Hybrid does not outperform dense on any of these four metrics in any language or category group.

BM25 has overall Recall@3 0.5521 and nDCG@3 0.5926. It returns no results for four answerable questions, while dense and hybrid retrieve all labelled relevant chunks in their top three for every question. These are retrieval-quality observations, not evidence of API failures.

## Saved-run scope and reproducibility

- Source result: `multilingual-realistic-v1-gemini-approved-16.json` (same directory).
- Result SHA-256: `d4c794a299446bca393c2229921386dc6008c114f141f162f82a5a0a2ce4a3d9`.
- Approved dataset: `../datasets/multilingual-realistic-v1-approved-16.json`; SHA-256 `748b493fa67445e41135e487dfc975013457aac81acaf49dcc03af4762046ae4`. The current file matches the hash recorded in the result.
- Corpus SHA-256: `900528bf9dc7096bcb089c4d26d3532b2de57adf6cc18af7c634d5846c7a35bd`; current corpus hash matches.
- Official evaluation, `gemini_live_embeddings`, 16 explicitly approved questions, 48 query-method records. All 16 questions have relevant evidence; no no-evidence questions are represented.
- Corpus contains 12 synthetic English-language documents and 48 chunks. This subset's queries cover 8 documents. Telugu, Hindi and mixed-language labels describe the queries, not translated source documents.
- Embeddings: Gemini `gemini-embedding-2`, 768 dimensions; cosine distance; batch size 16; configured retries 2; timeout 30 seconds.
- Document format: `title: none | text: ...`; query format: `task: search result | query: ...`.
- Top-K: 3; candidate limit: 10; RRF constant: 60. Searches are scoped to each question's selected document, with only four source chunks per document.
- Storage: isolated SQLite and temporary Chroma; google-genai 2.34.0; chromadb 1.5.9.
- Recorded run: 2026-11-26T18:09:58.681511+00:00 to 2026-11-26T18:10:23.028113+00:00 (UTC), equivalent to 26 November 2026, 23:39:58 to 23:40:23 Asia/Kolkata.
- This report analyzes existing rankings only. No retrieval, embedding requests, database operations, or evaluation execution were performed.

## Metric definitions

Values are macro averages over questions, rounded to four decimal places. Group N counts unique questions, not the three method records per question. All methods use identical questions within each group.

- Recall@3: number of relevant chunks in the first three unique results divided by all labelled relevant chunks.
- Precision@3: relevant chunks in the first three divided by 3, even when fewer results are returned.
- MRR: reciprocal rank of the first relevant chunk, averaged over questions. The implementation uses the entire returned candidate list, not only the first three.
- nDCG@3: graded discounted gain in the first three divided by the ideal graded ranking, using gain `2^grade - 1` and discount `log2(rank + 1)` with one-based rank.
- Grades 1 and 2 both count as relevant for recall, precision and MRR. nDCG distinguishes partial Grade 1 evidence from Grade 2 evidence.

Precision need not reach 1.0 when retrieval is ideal: a question with one relevant chunk can score at most 1/3 at K=3, and one with two can score at most 2/3. The mean precision ceiling for these 16 labels is 0.6667, achieved by dense and hybrid. MRR=1 does not guarantee that a Grade 2 chunk is first: Grade 1 also counts as a hit.

## Overall comparison

| Method | N | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---:|---:|---:|---:|---:|
| bm25 | 16 | 0.5521 | 0.3958 | 0.7188 | 0.5926 |
| dense | 16 | 1.0000 | 0.6667 | 1.0000 | 0.9866 |
| hybrid | 16 | 1.0000 | 0.6667 | 1.0000 | 0.9671 |

## Language comparison

| Group | N | Method | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---:|---|---:|---:|---:|---:|
| English | 4 | bm25 | 0.7500 | 0.5833 | 1.0000 | 0.7754 |
| English | 4 | dense | 1.0000 | 0.7500 | 1.0000 | 1.0000 |
| English | 4 | hybrid | 1.0000 | 0.7500 | 1.0000 | 0.9402 |
| Hindi | 3 | bm25 | 0.3333 | 0.2222 | 0.6667 | 0.5508 |
| Hindi | 3 | dense | 1.0000 | 0.5556 | 1.0000 | 0.9880 |
| Hindi | 3 | hybrid | 1.0000 | 0.5556 | 1.0000 | 0.9880 |
| Mixed-language | 4 | bm25 | 1.0000 | 0.6667 | 0.8750 | 0.9148 |
| Mixed-language | 4 | dense | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| Mixed-language | 4 | hybrid | 1.0000 | 0.6667 | 1.0000 | 0.9910 |
| Telugu | 5 | bm25 | 0.1667 | 0.1333 | 0.4000 | 0.2137 |
| Telugu | 5 | dense | 1.0000 | 0.6667 | 1.0000 | 0.9643 |
| Telugu | 5 | hybrid | 1.0000 | 0.6667 | 1.0000 | 0.9571 |

Dense versus hybrid: recall, precision and MRR tie in every group. The distinctions below are exclusively nDCG@3 differences.

| Group | Better method | Dense minus hybrid nDCG@3 |
|---|---|---:|
| English | Dense | 0.0598 |
| Hindi | Tie | 0.0000 |
| Mixed-language | Dense | 0.0090 |
| Telugu | Dense | 0.0072 |

## Category comparison

| Group | N | Method | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---:|---|---:|---:|---:|---:|
| multi_condition | 7 | bm25 | 0.6905 | 0.4762 | 0.7857 | 0.6753 |
| multi_condition | 7 | dense | 1.0000 | 0.7143 | 1.0000 | 0.9745 |
| multi_condition | 7 | hybrid | 1.0000 | 0.7143 | 1.0000 | 0.9642 |
| numerical_date | 1 | bm25 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| numerical_date | 1 | dense | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| numerical_date | 1 | hybrid | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| reference_keyword | 4 | bm25 | 0.7500 | 0.5833 | 1.0000 | 0.9131 |
| reference_keyword | 4 | dense | 1.0000 | 0.7500 | 1.0000 | 1.0000 |
| reference_keyword | 4 | hybrid | 1.0000 | 0.7500 | 1.0000 | 0.9910 |
| semantic_paraphrase | 2 | bm25 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| semantic_paraphrase | 2 | dense | 1.0000 | 0.5000 | 1.0000 | 1.0000 |
| semantic_paraphrase | 2 | hybrid | 1.0000 | 0.5000 | 1.0000 | 1.0000 |
| table_evidence | 2 | bm25 | 0.5000 | 0.3333 | 1.0000 | 0.5508 |
| table_evidence | 2 | dense | 1.0000 | 0.6667 | 1.0000 | 0.9820 |
| table_evidence | 2 | hybrid | 1.0000 | 0.6667 | 1.0000 | 0.8803 |

Dense versus hybrid: recall, precision and MRR tie in every group. The distinctions below are exclusively nDCG@3 differences.

| Group | Better method | Dense minus hybrid nDCG@3 |
|---|---|---:|
| multi_condition | Dense | 0.0103 |
| numerical_date | Tie | 0.0000 |
| reference_keyword | Dense | 0.0090 |
| semantic_paraphrase | Tie | 0.0000 |
| table_evidence | Dense | 0.1016 |

English and mixed-language queries have higher BM25 recall than Telugu and Hindi in this subset. This pattern is consistent with lexical overlap against English source text, but the small, differently composed groups do not establish language as the sole cause. Both semantic-paraphrase questions are Telugu; the only numerical/date question is Hindi. Category and language effects are therefore confounded.

## Failed and weak queries

A complete retrieval miss means no labelled relevant evidence was returned (here, BM25 returned an empty list). Other weaknesses below mean incomplete top-three evidence or nDCG@3 below 1.0. Low precision alone is not treated as a failure because of the label-dependent ceiling.

### Complete BM25 misses

| Query | Language | Category | BM25 Recall / Precision / MRR / nDCG | Dense and hybrid Recall / Precision / MRR / nDCG |
|---|---|---|---|---|
| academic-q02 | Telugu | semantic_paraphrase | 0 / 0 / 0 / 0 | 1.0000 / 0.3333 / 1.0000 / 1.0000 |
| academic-q03 | Hindi | numerical_date | 0 / 0 / 0 / 0 | 1.0000 / 0.3333 / 1.0000 / 1.0000 |
| policy-q04 | Telugu | multi_condition | 0 / 0 / 0 / 0 | 1.0000 / 0.6667 / 1.0000 / 1.0000 |
| circular-q02 | Telugu | semantic_paraphrase | 0 / 0 / 0 / 0 | 1.0000 / 0.6667 / 1.0000 / 1.0000 |

### Incomplete BM25 evidence and ordering weaknesses

| Query | BM25 Recall@3 | BM25 MRR | BM25 nDCG@3 | Observed issue |
|---|---:|---:|---:|---|
| internship-q04 | 0.3333 | 1.0000 | 0.2421 | Only internship-c1 (Grade 1) returned; Grade 2 internship-c2 and Grade 1 internship-c4 missing. |
| research-q01 | 0.5000 | 1.0000 | 0.8262 | research-c3 (Grade 1) is rank 4, outside top three. |
| research-q05 | 0.5000 | 1.0000 | 0.2754 | Grade 1 research-c1 ranks first; Grade 2 research-c3 is rank 4. |
| policy-q05 | 0.5000 | 1.0000 | 0.8262 | policy-c2 (Grade 1) missing; only policy-c3 and irrelevant policy-c1 returned. |
| employment-q01 | 0.5000 | 1.0000 | 0.8262 | employment-c3 (Grade 1) missing; only employment-c1 returned. |
| employment-q04 | 0.5000 | 1.0000 | 0.8262 | employment-c2 (Grade 1) missing; irrelevant employment-c3 returned. |
| fees-q04 | 1.0000 | 0.5000 | 0.6590 | Irrelevant fees-c3 ranks first; relevant fees-c2 and fees-c1 rank second and third. |

### Dense/hybrid ranking concerns

- `internship-q04`: dense and hybrid nDCG@3 = 0.8213. Both put Grade 1 `internship-c1` before Grade 2 `internship-c2`, followed by Grade 1 `internship-c4`. Evidence coverage is complete, but the most useful evidence is not first.
- `policy-q05`: both score 0.9639. Grade 2 `policy-c3` is first, but irrelevant `policy-c1` is ahead of Grade 1 `policy-c2`.
- `research-q05`: dense scores 1.0000; hybrid falls to 0.7967 by placing Grade 1 `research-c1` ahead of Grade 2 `research-c3`. This is the largest dense-to-hybrid nDCG loss (0.2033).
- `research-q01`, `fees-q04`, `employment-q04`: dense scores 1.0000; hybrid scores 0.9639 for each. Hybrid places an irrelevant chunk second and the Grade 1 chunk third. Relevant evidence remains within top three.

These observed ranking changes are consistent with fusion promoting BM25-favoured chunks, but the saved result does not include the hybrid component ranks or the exact dense response used inside each hybrid call. It cannot prove a complete causal decomposition of the RRF score. No label changes are proposed.

## Per-question audit trail

All 16 queries are included below. Chunk labels map to the stable chunk IDs in the hash-matched approved dataset. Rankings show the first three saved results (or all results if fewer); `g0/g1/g2` are existing relevance grades. This is analysis of existing judgments, not a new review or approval.

### academic-q01 (English; reference_keyword)

Under AR-27, what minimum credits and CGPA do I need to graduate?

Relevant labels: `academic-c1` (Grade 2), `academic-c3` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | academic-c1 (g2) > academic-c3 (g1) > academic-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| dense | academic-c1 (g2) > academic-c3 (g1) > academic-c2 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | academic-c1 (g2) > academic-c3 (g1) > academic-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |

### academic-q02 (Telugu; semantic_paraphrase)

ఒక తప్పిన ఓపెన్ ఎలెక్టివ్ బదులు ఇంకో కోర్సు తీసుకుంటే పాత ఫెయిల్ రికార్డు పోతుందా?

Relevant labels: `academic-c2` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | Empty | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dense | academic-c2 (g2) > academic-c4 (g0) > academic-c1 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| hybrid | academic-c2 (g2) > academic-c4 (g0) > academic-c1 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |

### academic-q03 (Hindi; numerical_date)

वैकल्पिक विषय बदलने की अर्जी कब तक देनी है, और निर्णय कब आएगा?

Relevant labels: `academic-c4` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | Empty | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dense | academic-c4 (g2) > academic-c2 (g0) > academic-c1 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| hybrid | academic-c4 (g2) > academic-c2 (g0) > academic-c1 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |

### academic-q04 (Mixed-language; multi_condition)

AR-27లో audit credits graduationకి count అవుతాయా, failed core courseని electiveతో replace చేయవచ్చా?

Relevant labels: `academic-c1` (Grade 1), `academic-c2` (Grade 1), `academic-c3` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | academic-c2 (g1) > academic-c1 (g1) > academic-c3 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dense | academic-c1 (g1) > academic-c2 (g1) > academic-c3 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| hybrid | academic-c1 (g1) > academic-c2 (g1) > academic-c3 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

### scholarship-q04 (Mixed-language; multi_condition)

Certified disabilityతో 77% marks, income 230000 ఉంటే SCH-09కి eligibleనా?

Relevant labels: `scholarship-c1` (Grade 1), `scholarship-c2` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | scholarship-c2 (g1) > scholarship-c1 (g1) > scholarship-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| dense | scholarship-c1 (g1) > scholarship-c2 (g1) > scholarship-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | scholarship-c1 (g1) > scholarship-c2 (g1) > scholarship-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |

### internship-q04 (Telugu; multi_condition)

మూడో సంవత్సరం ఎలక్ట్రానిక్స్‌లో 7.2 సీజీపీఏ, బ్యాక్‌లాగ్‌లు లేవు. కాలేజీ నామినేషన్ లేకుండా ఫారం మాత్రమే పంపితే సరిపోతుందా?

Relevant labels: `internship-c1` (Grade 1), `internship-c2` (Grade 2), `internship-c4` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | internship-c1 (g1) | 0.3333 | 0.3333 | 1.0000 | 0.2421 |
| dense | internship-c1 (g1) > internship-c2 (g2) > internship-c4 (g1) | 1.0000 | 1.0000 | 1.0000 | 0.8213 |
| hybrid | internship-c1 (g1) > internship-c2 (g2) > internship-c4 (g1) | 1.0000 | 1.0000 | 1.0000 | 0.8213 |

### research-q01 (English; reference_keyword)

Under RP-08, what is measured and how many volunteers are planned?

Relevant labels: `research-c1` (Grade 2), `research-c3` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | research-c1 (g2) > research-c2 (g0) > research-c4 (g0) | 0.5000 | 0.3333 | 1.0000 | 0.8262 |
| dense | research-c1 (g2) > research-c3 (g1) > research-c2 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | research-c1 (g2) > research-c2 (g0) > research-c3 (g1) | 1.0000 | 0.6667 | 1.0000 | 0.9639 |

### research-q04 (Mixed-language; multi_condition)

18+ studentగా consent ఇవ్వగలను, కానీ investigator assessed courseలో ఉన్నాను; RP-08లో volunteer కావచ్చా?

Relevant labels: `research-c2` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | research-c2 (g2) > research-c1 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| dense | research-c2 (g2) > research-c1 (g0) > research-c3 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |
| hybrid | research-c2 (g2) > research-c1 (g0) > research-c3 (g0) | 1.0000 | 0.3333 | 1.0000 | 1.0000 |

### research-q05 (English; table_evidence)

How many participants are assigned to each message, and for how long are they observed?

Relevant labels: `research-c1` (Grade 1), `research-c3` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | research-c1 (g1) > research-c2 (g0) > research-c4 (g0) | 0.5000 | 0.3333 | 1.0000 | 0.2754 |
| dense | research-c3 (g2) > research-c1 (g1) > research-c4 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | research-c1 (g1) > research-c3 (g2) > research-c2 (g0) | 1.0000 | 0.6667 | 1.0000 | 0.7967 |

### policy-q04 (Telugu; multi_condition)

గుర్తింపు కీ ఇంకా ఉన్న ట్రాన్స్‌క్రిప్ట్‌ను బయట పరిశోధకుడికి ఇవ్వాలంటే ఏ నిల్వ స్థాయి, ఏ అనుమతులు వర్తిస్తాయి?

Relevant labels: `policy-c1` (Grade 1), `policy-c2` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | Empty | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dense | policy-c1 (g1) > policy-c2 (g1) > policy-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | policy-c1 (g1) > policy-c2 (g1) > policy-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |

### policy-q05 (Hindi; table_evidence)

परियोजना बंद होने के बाद सहमति पत्र और anonymised transcript कितने वर्ष रखने हैं?

Relevant labels: `policy-c2` (Grade 1), `policy-c3` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | policy-c3 (g2) > policy-c1 (g0) | 0.5000 | 0.3333 | 1.0000 | 0.8262 |
| dense | policy-c3 (g2) > policy-c1 (g0) > policy-c2 (g1) | 1.0000 | 0.6667 | 1.0000 | 0.9639 |
| hybrid | policy-c3 (g2) > policy-c1 (g0) > policy-c2 (g1) | 1.0000 | 0.6667 | 1.0000 | 0.9639 |

### fees-q01 (English; reference_keyword)

Which FS-12 charge is a one-time refundable payment rather than recurring tuition?

Relevant labels: `fees-c1` (Grade 2), `fees-c2` (Grade 1), `fees-c3` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | fees-c1 (g2) > fees-c3 (g1) > fees-c2 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dense | fees-c1 (g2) > fees-c2 (g1) > fees-c3 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| hybrid | fees-c1 (g2) > fees-c2 (g1) > fees-c3 (g1) | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

### fees-q04 (Mixed-language; multi_condition)

Caution deposit refundable కాబట్టి చదువుతున్నప్పుడే దాన్ని tuition duesకి adjust చేయవచ్చా?

Relevant labels: `fees-c1` (Grade 1), `fees-c2` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | fees-c3 (g0) > fees-c2 (g2) > fees-c1 (g1) | 1.0000 | 0.6667 | 0.5000 | 0.6590 |
| dense | fees-c2 (g2) > fees-c1 (g1) > fees-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | fees-c2 (g2) > fees-c3 (g0) > fees-c1 (g1) | 1.0000 | 0.6667 | 1.0000 | 0.9639 |

### circular-q02 (Telugu; semantic_paraphrase)

లైబ్రరీ బకాయి ఉంటే ప్రస్తుతం చదువుతున్నానని చూపించే సర్టిఫికెట్ కూడా ఆపేస్తారా?

Relevant labels: `circular-c1` (Grade 1), `circular-c2` (Grade 2).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | Empty | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dense | circular-c2 (g2) > circular-c1 (g1) > circular-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | circular-c2 (g2) > circular-c1 (g1) > circular-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |

### employment-q01 (Hindi; reference_keyword)

LP-07 किन कर्मचारियों पर लागू होता है और वार्षिक छुट्टी कितनी है?

Relevant labels: `employment-c1` (Grade 2), `employment-c3` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | employment-c1 (g2) | 0.5000 | 0.3333 | 1.0000 | 0.8262 |
| dense | employment-c1 (g2) > employment-c3 (g1) > employment-c2 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | employment-c1 (g2) > employment-c3 (g1) > employment-c2 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |

### employment-q04 (Telugu; multi_condition)

నేను ట్రైనీని. LP-07లోని 18 రోజుల సెలవు, ఆరు రోజుల క్యారీ ఫార్వర్డ్ నాకు ఆటోమేటిక్‌గా వర్తిస్తాయా?

Relevant labels: `employment-c1` (Grade 2), `employment-c2` (Grade 1).

| Method | Saved top three (grade) | Recall@3 | Precision@3 | MRR | nDCG@3 |
|---|---|---:|---:|---:|---:|
| bm25 | employment-c1 (g2) > employment-c3 (g0) | 0.5000 | 0.3333 | 1.0000 | 0.8262 |
| dense | employment-c1 (g2) > employment-c2 (g1) > employment-c3 (g0) | 1.0000 | 0.6667 | 1.0000 | 1.0000 |
| hybrid | employment-c1 (g2) > employment-c3 (g0) > employment-c2 (g1) | 1.0000 | 0.6667 | 1.0000 | 0.9639 |

## Verification and limits

- Recomputed all 192 per-row recall/precision/MRR/nDCG values directly from the saved rankings and approved grades, and checked all 120 corresponding overall/language/category aggregate values: 312 numeric comparisons passed within 1e-12.
- Confirmed 48 distinct query-method records covering exactly 16 approved query IDs, one row per method per question; language/category labels agree with the approved dataset.
- Group counts are English 4, Telugu 5, Hindi 3, mixed 4; multi_condition 7, numerical_date 1, reference_keyword 4, semantic_paraphrase 2, table_evidence 2.
- The dataset and corpus hashes match the saved run. No original result or benchmark asset was edited.
- Empty-result accuracy for no-evidence questions cannot be calculated: none of the 16 questions is unanswerable. The saved value is null for every method/group. These results cannot establish safe abstention.
- Quality of the other 56 unapproved questions is not measured here. There are no observations for categories absent from this export.
- There is only one saved run and very small group sizes (as low as one question). No repeated-run variability or statistically established advantage is available.
- This is real Gemini embedding retrieval over synthetic, human-approved benchmark material. It does not establish performance on private real-world documents, cross-document search, answer generation, or production PostgreSQL concurrency.
- Raw provider requests/responses and error logs are not in this artifact. The report's live-Gemini identification relies on its recorded mode/configuration; the final result alone cannot establish whether transient requests were retried.

## Recommendation

Keep dense retrieval as the stronger measured baseline for this approved subset. Hybrid provides no recall gain here and slightly worsens graded ordering, especially on research-q05. Do not infer that hybrid is universally worse: this is a narrow, document-scoped sample. Further human-approved coverage, including no-evidence questions and more balanced language/category combinations, is needed before drawing broader conclusions or choosing additional retrieval techniques.
