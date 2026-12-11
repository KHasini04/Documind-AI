# Human Review Workbook: multilingual-native-v1

> **Draft Status:** All 48 questions are currently in `draft_unreviewed` status. **Zero** questions are approved. This workbook is prepared for human expert review and adjudication under Schema Version 2.

- **Dataset File:** [`corpus.json`](corpus.json) (draft benchmark with 48 questions)
- **Baseline Corpus-Only Checkpoint:** [`corpus-only.json`](corpus-only.json) (immutable 60-chunk baseline, 0 questions)
- **Pre-Correction Backup:** [`corpus.pre-review-backup.json`](corpus.pre-review-backup.json)
- **Dataset Version:** `multilingual-native-v1` (Schema v2)
- **Dataset SHA-256:** `1b1d73a96bc91a56b17d6dbd54179c760e58482e937d2bfb714dc4791389f270`
- **Label Status:** `draft_unreviewed`
- **Documents:** 4 (2 Telugu, 2 Hindi)
- **Total Chunks:** 60 production-aligned chunks
- **Total Authored Questions:** 48 (40 answerable, 8 unanswerable)
- **Total Positive Judgments:** 58 (Grade 2: 39, Grade 1: 19, Grade 0: 662)

## Instructions and Review Checklist

This review workbook provides complete human inspection visibility over all 48 draft benchmark queries and their chunk-level relevance judgments. Each query has been evaluated against all chunks in its target document.

### Relevance Grade Scale
- **Grade 0 (Irrelevant):** The chunk contains no evidence answering the question.
- **Grade 1 (Partially Relevant):** The chunk provides partial or contextual support but does not independently provide a complete answer.
- **Grade 2 (Highly Relevant):** The chunk directly, substantively, and accurately answers the question.

### Human Review Checklist
- [ ] **Linguistic Naturalness:** The question text reflects natural phrasing in Telugu, Hindi, English, or mixed-language without mechanical artifact.
- [ ] **Cross-Language Fidelity:** For cross-language queries (e.g. Hindi/English queries targeting Telugu documents or vice versa), the information need accurately maps to the source content.
- [ ] **Evidence Grounding:** Quoted evidence strings are exact character-for-character substrings of the source chunk.
- [ ] **Judgment Consistency:** All chunks for the document have explicit grades (0, 1, or 2); expected positive IDs match positive grades.
- [ ] **Abstention Verification:** Unanswerable (`no_evidence`) queries have genuine document-wide absence confirmed with a documented reason.
- [ ] **Multi-evidence Verification:** Multi-evidence questions require more than one distinct chunk to provide a complete answer.

## Benchmark Summary and Distributions

### Document Corpus Overview
| Document ID | Title | Language | Chunks | Characters | External Processing Gate |
|---|---|:---:|:---:|:---:|:---:|
| `te-language-resources` | అంతర్జాలంలో తెలుగు భాషానిధులు, సాంకేతికవనరులు | `te` | 21 | 32,630 | Eligible (True) |
| `te-teacher-sustainability` | తెలుగు భాషాపరిరక్షణ, సుస్థిరత : విద్య, సాంకేతికత, భాషావిధానాలలో ఉపాధ్యాయుల పాత్ర | `te` | 21 | 30,719 | Eligible (True) |
| `hi-water-security` | जल पर अखिल भारतीय वार्षिक राज्य मंत्रियों के सम्मेलन में प्रधानमंत्री के वीडियो संदेश का मूल पाठ | `hi` | 8 | 8,882 | Local-Only (Null) |
| `hi-metrology` | दिल्ली में आयोजित नेशनल मेट्रोलॉजी कान्कलेव के अवसर पर प्रधानमंत्री के उद्घाटन भाषण का मूल पाठ | `hi` | 10 | 11,746 | Local-Only (Null) |

---

## Query Adjudication Sheets

### Document: `te-language-resources` — అంతర్జాలంలో తెలుగు భాషానిధులు, సాంకేతికవనరులు (12 Questions)

#### Query `te-lang-q01` [reference_keyword]
- **Question:** భారత ప్రభుత్వం ప్రారంభించిన ‘భాషిణి’ ప్రాజెక్ట్ ఎప్పుడు ప్రారంభమైంది మరియు ఇందులో తెలుగుకు ఎన్ని వాక్యాల పాఠ్యభాషానిధి ఉంది?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['bfea5887ddd1d0dae6ea880710973ec6d1681e679d4b7b2f249d995619652da9']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bfea5887ddd1d0da...` (Ordinal 3, Grade 2):
  > "నేషనల్ లాంగ్వేజ్ టెక్నాలజీ మిషన్ కింద 2022 జూలైలో గౌరవ ప్రధానమంత్రి శ్రీ నరేంద్రమోదీ చేతుల మీదుగా ప్రారంభమైంది. తెలుగుకు 64,08,913 వాక్యాల పాఠ్యభాషానిధిని,"
  - *Explanation:* భాషిణి ప్రాజెక్ట్ 2022 జూలైలో ప్రారంభించబడిందని, తెలుగుకు 64,08,913 వాక్యాల పాఠ్యభాషానిధి ఉందని ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q02` [reference_keyword]
- **Question:** ట్రిపుల్ ఐటీ హైదరాబాద్ పరిశోధకుడు జి.రామ రోహిత్ రెడ్డి రూపొందించిన ‘సెంటిరామా’ కార్పస్ ప్రత్యేకత ఏమిటి?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['af57ec6fffd5048a8ec9d119516c667214402d4094c68d59e5572d3bac876834']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `af57ec6fffd5048a...` (Ordinal 11, Grade 2):
  > "లాంగ్వేజ్ టెక్నాలజీస్ రీసెర్చ్ సెంటర్ లో జి.రామ రోహిత్ రెడ్డి ‘సెంటిరామా’ అనే కార్పస్ ను రూపొందించారు. కార్పస్ 2-వాల్యూ స్కేల్ ఉపయోగించి నాలుగు డేటాసెట్లను కలిగి ఉంటుంది."
  - *Explanation:* జి.రామ రోహిత్ రెడ్డి రూపొందించిన సెంటిరామా కార్పస్ నాలుగు డేటాసెట్లతో కూడిన సెంటిమెంట్ విశ్లేషణ వనరు అని ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q03` [reference_keyword]
- **Question:** ఆంధ్రభారతి నిఘంటువుల సంఖ్యను 71కి పెంచే ప్రాజెక్టుకు ఏ సంస్థ సహకరిస్తోంది?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['795d6718676bf578a55afbd0dde4a624b3b8a9cde2b9b7addbbfb699da224e17']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `795d6718676bf578...` (Ordinal 14, Grade 2):
  > "నిఘంటువుల సంఖ్యను 71కి పెంచే ప్రయత్నానికి ‘తానా’ సంస్థ సహకరిస్తోంది."
  - *Explanation:* ఆంధ్రభారతి నిఘంటువుల ప్రాజెక్టుకు ఉత్తర అమెరికా తెలుగు సంఘం (తానా) సహకరిస్తున్నట్లు ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q04` [semantic_paraphrase]
- **Question:** కంప్యూటర్లు తెలుగు భాషను అర్థం చేసుకోవడంలో మొదటి దశ ఏమిటి మరియు యూనికోడ్ ప్రాధాన్యత ఏమిటి?
- **Language:** `te` | **Category:** `semantic_paraphrase` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['08486358ee43c259a12e43cd0c5cd4943874ce8fda30463918f7c0bcf1b49c79']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `08486358ee43c259...` (Ordinal 2, Grade 2):
  > "కంప్యూటర్లు మానవభాషను అర్థం చేసుకోవడానికి వీలు కల్పించడంలో మొదటి దశ ఎన్కోడింగ్, ఇది తెలుగు అక్షరాలకు ప్రత్యేక కోడ్లను కేటాయించే యూనికోడ్ పథకం ద్వారా సాధ్యమవుతుంది."
  - *Explanation:* మానవభాషను కంప్యూటర్లు అర్థం చేసుకోవడానికి ఎన్కోడింగ్ ప్రాథమిక దశ అని మరియు యూనికోడ్ కోడ్ల కేటాయింపును వివరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q05` [semantic_paraphrase]
- **Question:** అంతర్జాలంలో ఉచితంగా లభించే ప్రామాణికమైన తెలుగు భాషానిధులు పరిశోధకులకు ఏ విధంగా సహాయపడతాయి?
- **Language:** `te` | **Category:** `semantic_paraphrase` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['8744cae07fc17b090eeeae902e7054cf2baa38bcbf11c8d9d58ae9a9c01da249', '3d4f4e6402aec25e07e2f852681166c5682108cbe64342acb2f16fb17850d985', '795d6718676bf578a55afbd0dde4a624b3b8a9cde2b9b7addbbfb699da224e17', '0e4fe4243dc894518de298c630c61686f71008dbc7f00b5b932039fff045fe17']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `8744cae07fc17b09...` (Ordinal 13, Grade 2):
  > "తెలుగుకు సాంకేతిక వనరులు ఎక్కువగానే అందుబాటులో ఉన్నాయి. లక్షలాది పుస్తకాలు, వ్యాసాలు, మాసపత్రికలు, నిఘంటువులు వివిధ జాలవేదికల్లో ఉచితంగా అందుబాటులో ఉన్నాయి."
  - *Explanation:* పరిశోధకులు, డెవలపర్లు మరియు విద్యార్థులకు ఉచిత డిజిటల్ వనరులు ఒకేచోట అందుబాటులోకి రావడం వల్ల కలిగే ప్రయోజనాన్ని వివరిస్తుంది.
- Chunk `3d4f4e6402aec25e...` (Ordinal 0, Grade 1):
  > "వందల్లో నిఘంటువులు, లక్షల్లో ముద్రితగ్రంథాలు, పత్రికలు, వ్యాసాలు ఉచితంగా అందుబాటులో ఉన్నాయి. ఇవన్నీ తెలుగు పరిశోధనను మరింత అభివృద్ధి చేయటానికి ఉపకరిస్తాయి."
  - *Explanation:* ఉచితంగా లభించే నిఘంటువులు, గ్రంథాలు, పత్రికలు పరిశోధనను అభివృద్ధి చేయడానికి ఎలా ఉపకరిస్తాయో సారాంశంలో తెలుపుతుంది.
- Chunk `795d6718676bf578...` (Ordinal 14, Grade 1):
  > "ఇక్కడ తెలుగు సాహిత్యంలోని వివిధ సాహితీ ప్రక్రియలకు సంబంధించిన పాఠం టైప్ చేయించి అందుబాటులో ఉంచారు. ఇది నకలు చేసుకోవటానికి అనుకూలమైనది. పరిశోధకులకు ఎంతగానో ఉపకరిస్తుంది."
  - *Explanation:* ఆంధ్రభారతి వంటి వేదికల్లో టైప్ చేసిన పాఠ్యం పరిశోధకులకు నకలు చేసుకోవడానికి ఎలా ఉపకరిస్తుందో వివరిస్తుంది.
- Chunk `0e4fe4243dc89451...` (Ordinal 17, Grade 1):
  > "ప్రపంచంలో ఏ మూలనున్న తెలుగు పరిశోధకుడికైనా లేదా తెలుగు పై పరిశోధిస్తున్న ఏ ఇతర భాషీయుడికైనా ఈ నిఘంటువులు, పుస్తకాలు అందుబాటులో ఉన్న గొప్ప వనరులు."
  - *Explanation:* ప్రపంచవ్యాప్తంగా తెలుగు పరిశోధకులకు ఉచిత డిజిటల్ నిఘంటువులు మరియు పుస్తకాలు గొప్ప వనరులని ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `795d6718676bf578...` | 14 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q06` [semantic_paraphrase]
- **Question:** What is Project Vaani conducted by IISc Bangalore and ARTPARK, and what is its speech data target?
- **Language:** `en` | **Category:** `semantic_paraphrase` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['b2620dba0bf7bc0030b433175e1791dfe97dab9af545f66d912023bce1b3bf08']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `b2620dba0bf7bc00...` (Ordinal 5, Grade 2):
  > "వాణి అనేది సమ్మిళిత డిజిటల్ ఇండియా కోసం భాషాకృత్రిమమేధ సాంకేతికపరిజ్ఞానాన్ని, కంటెంట్ ను ముందుకు తీసుకెళ్లడానికి ఇండియన్ ఇన్స్టిట్యుట్ ఆఫ్ సైన్స్ (IISc), బెంగళూరు మరియు ఏఐ$రోబోటిక్స్ టెక్నాలజీ పార్క్ (ARTPARK) సంయుక్తంగా నిర్వహిస్తున్న ప్రాజెక్ట్."
  - *Explanation:* Explains that Project Vaani is an IISc and ARTPARK joint initiative to advance AI speech tech across diverse Indian languages.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q07` [reference_keyword]
- **Question:** Which institutions jointly undertake the Leipzig Corpora Collection providing resources in over 250 languages?
- **Language:** `en` | **Category:** `reference_keyword` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['af57ec6fffd5048a8ec9d119516c667214402d4094c68d59e5572d3bac876834']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `af57ec6fffd5048a...` (Ordinal 11, Grade 2):
  > "జర్మనీకి చెందిన లిప్జిగ్ విశ్వవిద్యాలయంలోని సాక్సన్ అకాడమీ ఆఫ్ సైన్సెస్ అండ్ హ్యుమానిటీస్, ఇన్ స్టిట్యూట్ ఫర్ అప్లైడ్ ఇన్ఫర్మేటిక్స్ సంయుక్తంగా చేపట్టిన ప్రాజెక్టు లిప్జిగ్ కార్పొరా కలెక్షన్."
  - *Explanation:* Confirms that Leipzig Corpora Collection is jointly undertaken by Leipzig University, Saxon Academy of Sciences, and Institute for Applied Informatics.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q08` [reference_keyword]
- **Question:** ओपन-सोर्स पैरेलल कॉर्पस (OPUS) में अंग्रेजी से तेलुगु में अनुवादित कितने वाक्य उपलब्ध हैं?
- **Language:** `hi` | **Category:** `reference_keyword` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['40cc50a7c8d035f344600ff0117cb7f7c0731cbb9946f4cdcab36c6c5c9195f3']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `40cc50a7c8d035f3...` (Ordinal 4, Grade 2):
  > "ఒపస్ లో ఆంగ్లం నుంచి తెలుగుకు సమాంతరంగా అనువదించిన 54,363,342 వాక్యాలు అందుబాటులో ఉన్నాయి."
  - *Explanation:* यह प्रमाणित करता है कि OPUS में अंग्रेजी से तेलुगु में 54,363,342 समानांतर वाक्य उपलब्ध हैं।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q09` [terminology_mismatch]
- **Question:** Telugu speech recognition మరియు training corpora కోసం OpenSLR ప్లాట్‌ఫామ్ ఎలాంటి speech datasets ని అందిస్తుంది?
- **Language:** `mixed` | **Category:** `terminology_mismatch` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['9b50f6741380adf40b70db04990256223aadceb679948d8528f7290f043bf535']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `9b50f6741380adf4...` (Ordinal 10, Grade 2):
  > "ఓపెన్ఎస్ఎల్ఆర్ అనేది స్పీచ్, భాషా వనరులను నడపడానికి ఏర్పాటయినది. ఇది స్పీచ్ రికగ్నిషన్ కోసం ట్రైనింగ్ కార్పొరా వంటి స్పీచ్ రికగ్నిషన్ కు సంబంధించిన సాఫ్ట్వేర్. ఇది ఎక్కువ నాణ్యత కలిగిన తెలుగు మల్టీస్పీకర్ స్పీచ్ డేటాసెట్లను అందిస్తుంది."
  - *Explanation:* ఓపెన్‌ఎస్ఎల్‌ఆర్ ప్లాట్‌ఫామ్ నాణ్యమైన తెలుగు మల్టీస్పీకర్ స్పీచ్ డేటాసెట్లను అందిస్తుందని నిర్ధారిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q10` [multi_condition]
- **Question:** తెలుగు సహజ భాషా ప్రాసెసింగ్ కోసం ఏఐ4భారత్ (AI4Bharat) మరియు ప్రాజెక్ట్ వాణి (Vaani) అందిస్తున్న వాగ్భాషా (Speech/Audio) డేటా పరిమాణాలు ఎంత?
- **Language:** `te` | **Category:** `multi_condition` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** ['bfea5887ddd1d0dae6ea880710973ec6d1681e679d4b7b2f249d995619652da9', 'b2620dba0bf7bc0030b433175e1791dfe97dab9af545f66d912023bce1b3bf08']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bfea5887ddd1d0da...` (Ordinal 3, Grade 1):
  > "తెలుగులో 16,278.7 మిలియన్ పదాల పాఠ్యభాషానిధిని, 136 గంటల వాగ్భాషానిధిని రూపొందించింది."
  - *Explanation:* ఏఐ4భారత్ రూపొందించిన 136 గంటల తెలుగు వాగ్భాషానిధి వివరాలను అందిస్తుంది.
- Chunk `b2620dba0bf7bc00...` (Ordinal 5, Grade 1):
  > "తెలుగు మాట్లాడేవారినుంచి 1,487.08 గంటల వాగ్భాషానిధిని సేకరించి అందుబాటులో ఉంచారు."
  - *Explanation:* ప్రాజెక్ట్ వాణి ద్వారా సేకరించిన 1,487.08 గంటల వాగ్భాషా డేటాను ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q11` [no_evidence]
- **Question:** ప్రాచీన తెలుగు తాళపత్ర గ్రంథాల రసాయన శుద్ధి పద్ధతులు మరియు ఫంగస్ నివారణ రసాయనాల ఖర్చు వివరాలు ఏమిటి?
- **Language:** `te` | **Category:** `no_evidence` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The article is a survey of contemporary digital text/speech corpora, online lexicons, and machine translation tools; it does not discuss palm-leaf manuscript preservation chemistry, fungal treatment chemicals, or archival restoration costs.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-lang-q12` [no_evidence]
- **Question:** తెలుగు అంధ విద్యార్థుల కోసం ఉపయోగించే బ్రెయిలీ (Braille) ప్రింటర్ల హార్డ్‌వేర్ మోడల్స్ మరియు మార్కెట్ ధరలు ఎంత?
- **Language:** `te` | **Category:** `no_evidence` | **Target Document:** `te-language-resources`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The document focuses on software NLP resources, web corpora, and digital dictionaries; it contains no hardware specifications, manufacturing data, or retail prices for Telugu Braille printing devices.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `3d4f4e6402aec25e...` | 0 | 0 | Irrelevant (Grade 0) |
| `f1fea761b2a8c1ef...` | 1 | 0 | Irrelevant (Grade 0) |
| `08486358ee43c259...` | 2 | 0 | Irrelevant (Grade 0) |
| `bfea5887ddd1d0da...` | 3 | 0 | Irrelevant (Grade 0) |
| `40cc50a7c8d035f3...` | 4 | 0 | Irrelevant (Grade 0) |
| `b2620dba0bf7bc00...` | 5 | 0 | Irrelevant (Grade 0) |
| `c494d74f77439767...` | 6 | 0 | Irrelevant (Grade 0) |
| `71c6c9e680cdb0a6...` | 7 | 0 | Irrelevant (Grade 0) |
| `ce858853a2f1879b...` | 8 | 0 | Irrelevant (Grade 0) |
| `f5619549d725754a...` | 9 | 0 | Irrelevant (Grade 0) |
| `9b50f6741380adf4...` | 10 | 0 | Irrelevant (Grade 0) |
| `af57ec6fffd5048a...` | 11 | 0 | Irrelevant (Grade 0) |
| `70003922801ca19c...` | 12 | 0 | Irrelevant (Grade 0) |
| `8744cae07fc17b09...` | 13 | 0 | Irrelevant (Grade 0) |
| `795d6718676bf578...` | 14 | 0 | Irrelevant (Grade 0) |
| `1595bb280026ff5e...` | 15 | 0 | Irrelevant (Grade 0) |
| `e2788890eb82032d...` | 16 | 0 | Irrelevant (Grade 0) |
| `0e4fe4243dc89451...` | 17 | 0 | Irrelevant (Grade 0) |
| `8cc984285dd7fd40...` | 18 | 0 | Irrelevant (Grade 0) |
| `81247b64522e0d2c...` | 19 | 0 | Irrelevant (Grade 0) |
| `e29107af2c7a30bf...` | 20 | 0 | Irrelevant (Grade 0) |

---

### Document: `te-teacher-sustainability` — తెలుగు భాషాపరిరక్షణ, సుస్థిరత : విద్య, సాంకేతికత, భాషావిధానాలలో ఉపాధ్యాయుల పాత్ర (12 Questions)

#### Query `te-teach-q01` [table_evidence]
- **Question:** తెలుగు భాషా సుస్థిరతలో ఉపాధ్యాయుని ఆరు కీలక పాత్రల పట్టిక ప్రకారం 'డిజిటల్ భాష' పరిమాణం కింద ఉపాధ్యాయుల ప్రధాన పాత్ర ఏమిటి?
- **Language:** `te` | **Category:** `table_evidence` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['bf34c5880d006d72a9782cd53b632e57700866875d2364b528d385ca49467e9a']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bf34c5880d006d72...` (Ordinal 15, Grade 2):
  > "తెలుగు డిజిటల్ కంటెంట్, సాంకేతిక వనరులు, భాషా సాంకేతిక సాధనాల వినియోగాన్ని విస్తరించడం."
  - *Explanation:* పట్టికలోని క్రమ సంఖ్య 4 (డిజిటల్ భాష) పరిమాణం కింద ఉపాధ్యాయుల పాత్రను నేరుగా చూపుతుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q02` [reference_keyword]
- **Question:** బెర్నార్డ్ స్పోల్స్కీ (2004) ప్రకారం భాషా విధానం కేవలం ప్రభుత్వ ఉత్తర్వులకే పరిమితం కాకుండా ఏ మూడు అంశాల సమన్వయంగా ఉంటుంది?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['e916ad3841efc9f944b80aa574b31701bc3df7bb1a33a8fcc166d094797b23c1', 'f980aad61d45b7c83733c326ec60d56b406b98f6c61c0ef51c10d2d78b4e9d24']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `e916ad3841efc9f9...` (Ordinal 7, Grade 2):
  > "స్పోల్స్కీ (2004) భాషా విధానాన్ని కేవలం ప్రభుత్వ ఉత్తర్వులు, చట్టాలు లేదా అధికారిక ప్రకటనల సమాహారంగా కాకుండా, భాషా ఆచరణలు, భాషాపరమైన నమ్మకాలు, భాషా నిర్వహణ పరస్పర సంబంధంతో నిర్మితమయ్యే సామాజిక ప్రక్రియగా విశ్లేషించారు."
  - *Explanation:* స్పోల్స్కీ విశ్లేషించిన భాషా ఆచరణలు, నమ్మకాలు, నిర్వహణల సమన్వయాన్ని ధృవీకరిస్తుంది.
- Chunk `f980aad61d45b7c8...` (Ordinal 0, Grade 2):
  > "స్పోల్స్కీ (2004) భాషా విధానాన్ని ఆచరణలు, నమ్మకాలు, నిర్వహణల సమన్వయంగా విశ్లేషించారు"
  - *Explanation:* పరిశోధన సారాంశంలో స్పోల్స్కీ ప్రతిపాదించిన ఆచరణలు, నమ్మకాలు, నిర్వహణల సమన్వయాన్ని ధృవీకరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q03` [reference_keyword]
- **Question:** గార్సియా మరియు లీ వెయ్ (2014) ప్రతిపాదించిన ట్రాన్స్‌లాంగ్వేజింగ్ దృక్పథం విద్యార్థుల అభ్యసన ప్రక్రియలో దేనికి అవకాశం కల్పిస్తుంది?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['39a1fff4e231cc2e7ba9a901e17296be5e9a0fca2fa15a3b8d981a913a209693', 'f980aad61d45b7c83733c326ec60d56b406b98f6c61c0ef51c10d2d78b4e9d24', 'e53d43a3d0a3a1e18edb549668de0ba89569b8b7c3800c7444bebec36e38f5d2', 'a0c1ed4c1e86e5b71809d690a4a140c4a7d8eca723a02f43b9b80800cea9becc']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `39a1fff4e231cc2e...` (Ordinal 10, Grade 2):
  > "గార్సియా మరియు లీ వెయ్‌ (2014) ప్రతిపాదించిన ట్రాన్స్‌లాంగ్వేజింగ్‌ దృక్పథం విద్యార్థుల భాషా వనరులను అభ్యసనలో పరస్పరం అనుసంధానించగల వనరులుగా పరిగణిస్తుంది."
  - *Explanation:* విద్యార్థుల భాషా వనరులను అభ్యసనలో అనుసంధానించగల వనరులుగా పరిగణిస్తుందని ధృవీకరిస్తుంది.
- Chunk `f980aad61d45b7c8...` (Ordinal 0, Grade 1):
  > "గార్సియా మరియు లీ వెయ్‌ (2014) బహుభాషా విద్యలో ట్రాన్స్‌లాంగ్వేజింగ్‌ ద్వారా విద్యార్థుల సమగ్ర భాషా వనరుల వినియోగాన్ని ప్రతిపాదించారు."
  - *Explanation:* సారాంశంలో గార్సియా & లీ వెయ్ ట్రాన్స్‌లాంగ్వేజింగ్ ప్రతిపాదనను పేర్కొంటుంది.
- Chunk `e53d43a3d0a3a1e1...` (Ordinal 11, Grade 1):
  > "బహుభాషా విద్యలో ఇటీవలి ఆలోచనా పరిణామాల్లో ఒక ముఖ్యమైన మార్పు ఏమిటంటే, భాషలను పరస్పరం మూసివేసిన, స్వతంత్ర పెట్టెలుగా చూడకుండా, విద్యార్థి వద్ద ఉన్న మొత్తం భాషా సామర్థ్యాన్ని అభ్యసన వనరుగా పరిగణించడం."
  - *Explanation:* భాషలను మూసివేసిన పెట్టెలుగా చూడకుండా మొత్తం భాషా సామర్థ్యాన్ని అభ్యసన వనరుగా పరిగణించే దృక్పథాన్ని వివరిస్తుంది.
- Chunk `a0c1ed4c1e86e5b7...` (Ordinal 12, Grade 1):
  > "కాబట్టి ట్రాన్స్‌లాంగ్వేజింగ్‌ను కేవలం భాషా మార్పిడి లేదా అనువాద ప్రక్రియగా చూడటం దాని విద్యా సామర్థ్యాన్ని పరిమితం చేసినట్లవుతుంది. అది విద్యార్థి భాషా వనరులను ఏకీకృతం చేసి, భావనాత్మక అవగాహన, జ్ఞాన నిర్మాణం, భాషా వ్యక్తీకరణలను సమన్వయపరిచే బోధనా దృక్పథంగా పరిగణించవచ్చు."
  - *Explanation:* విద్యార్థి భాషా వనరులను ఏకీకృతం చేసి జ్ఞాన నిర్మాణం మరియు భావనాత్మక అవగాహనను సమన్వయపరిచే బోధనా దృక్పథాన్ని స్పష్టం చేస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `e53d43a3d0a3a1e1...` | 11 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `a0c1ed4c1e86e5b7...` | 12 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q04` [semantic_paraphrase]
- **Question:** సమకాలీన సామాజిక, ఆర్థిక మరియు విద్యా పరివర్తనల నేపథ్యంలో తెలుగు భాషా సుస్థిరత కోసం పాఠశాల మరియు ఉన్నత విద్యా రంగాల్లో కార్యాత్మక వినియోగ పరిధి ఏ విధంగా విస్తరించాలి?
- **Language:** `te` | **Category:** `semantic_paraphrase` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['3bc37f73cfcb5a32562b02101ca2082c1a50fa1f9979f7265cefb66581873f23', 'be52b6c1fcb98cd62ddfde36eabfc55b4dfcb13d6b1c62a7e774c09d71dafe53']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `3bc37f73cfcb5a32...` (Ordinal 3, Grade 2):
  > "సమకాలీన సామాజిక, ఆర్థిక, విద్యా, సాంకేతిక పరివర్తనల నేపథ్యంలో తెలుగు వినియోగ పరిధి కొత్త రూపాలను సంతరించుకుంటోంది. ముఖ్యంగా పాఠశాల విద్యలో మాధ్యమ ఎంపిక, ఉన్నత విద్యలో జ్ఞానోత్పత్తి భాష, పరిశోధనా రంగంలో భాషా వినియోగం, ఉపాధి మార్కెట్‌లో భాషా నైపుణ్యాల విలువ, పరిపాలనా–ప్రజా జీవితంలో భాషా వినియోగం, డిజిటల్ వేదికల్లో తెలుగు కంటెంట్ మరియు సాంకేతిక వనరుల లభ్యత వంటి అంశాలు తెలుగు భాషా సుస్థిరతను కొత్త కోణాల్లో పరిశీలించాల్సిన అవసరాన్ని కల్పిస్తున్నాయి."
  - *Explanation:* పాఠశాల, ఉన్నత విద్య, పరిశోధన, ఉపాధి మార్కెట్లలో తెలుగు వినియోగ పరిధి విస్తరించాల్సిన అవసరాన్ని స్పష్టం చేస్తుంది.
- Chunk `be52b6c1fcb98cd6...` (Ordinal 4, Grade 1):
  > "తరగతి గదిలో తెలుగు వినియోగాన్ని ప్రోత్సహించడం మాత్రమే ఉపాధ్యాయుని భాషా బాధ్యతగా పరిమితం కాకుండా, తెలుగు–ఆంగ్ల భాషా వనరులను సమన్వయిస్తూ బహుభాషా అభ్యసనానికి అవకాశాలు కల్పించడం, తెలుగులో ఆధునిక జ్ఞాన వనరులను సృష్టించడం, విద్యార్థుల్లో డిజిటల్ తెలుగు వినియోగ సామర్థ్యాన్ని పెంపొందించడం, తెలుగు నైపుణ్యాన్ని విద్యా–వృత్తి అవకాశాలతో అనుసంధానించడం, తరగతి గది వెలుపల కూడా తెలుగు కార్యాత్మక వినియోగానికి అనుకూలమైన వాతావరణాన్ని నిర్మించడం వంటి విస్తృత బాధ్యతలు ఉపాధ్యాయుని పాత్రలో భాగమవుతాయి."
  - *Explanation:* తరగతి గది మరియు వెలుపల ఆధునిక సందర్భాల్లో కార్యాత్మక వినియోగాన్ని విస్తరించే ఉపాధ్యాయుని బాధ్యతలను వివరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `be52b6c1fcb98cd6...` | 4 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q05` [semantic_paraphrase]
- **Question:** కోర్నై (2013) విశ్లేషణ మరియు సమకాలీన భాషా సుస్థిరతా దృక్పథం ప్రకారం డిజిటల్ ప్రపంచంలో సాంకేతిక ప్రాతినిధ్యం మరియు ఆన్‌లైన్ వినియోగ సామర్థ్యం భాషా మనుగడకు ఎందుకు కీలకం?
- **Language:** `te` | **Category:** `semantic_paraphrase` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['1c75830c4004736d908153cbf976af724d31a9fd86d19189aa6867644e6d076d', 'e53d43a3d0a3a1e18edb549668de0ba89569b8b7c3800c7444bebec36e38f5d2', '9ed8dcaa1109a29b29eace522f2325be29c446c94bbdc5e9b4d9f2ff6b36eed8']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `1c75830c4004736d...` (Ordinal 2, Grade 2):
  > "కోర్నై (2013) డిజిటల్ ప్రపంచంలో భాషా ఉనికిని విశ్లేషిస్తూ, ఒక భాష డిజిటల్ పరిసరాల్లో తన వినియోగ పరిధిని విస్తరించగలగడం దాని సమకాలీన మనుగడకు కీలకమైన అంశమని సూచించారు."
  - *Explanation:* డిజిటల్ పరిసరాల్లో వినియోగ పరిధిని విస్తరించడం భాష సమకాలీన మనుగడకు కీలకమని కోర్నై విశ్లేషణ తెలుపుతుంది.
- Chunk `e53d43a3d0a3a1e1...` (Ordinal 11, Grade 2):
  > "కోర్నై (2013) డిజిటల్ ప్రపంచంలో భాషా ప్రాతినిధ్యం, సాంకేతిక మద్దతు, ఆన్‌లైన్ వినియోగ సామర్థ్యాలను భాషా మనుగడకు ముఖ్య సూచికలుగా పరిగణించారు."
  - *Explanation:* డిజిటల్ పరిసరాల్లో సాంకేతిక మద్దతు మరియు ఆన్‌లైన్ వినియోగ సామర్థ్యాలు మనుగడకు సూచికలని నిర్ధారిస్తుంది.
- Chunk `9ed8dcaa1109a29b...` (Ordinal 5, Grade 1):
  > "మారుతున్న జీవనావసరాలకు అనుగుణంగా భాష తన కార్యాత్మక పరిధిని విస్తరించుకోవడం, నూతన జ్ఞానరంగాల్లో ప్రవేశించడం, కొత్త తరాలతో నిరంతర సంబంధాన్ని కొనసాగించడం, పరివర్తన చెందుతున్న సాంకేతిక పరిసరాల్లో తన ప్రాతినిధ్యాన్ని నిలుపుకోవడం వంటి సామర్థ్యాల సమాహారమే భాషా సుస్థిరతకు పునాది."
  - *Explanation:* సాంకేతిక పరిసరాల్లో ప్రాతినిధ్యం మరియు కార్యాత్మక విస్తరణ సుస్థిరతకు పునాది అని వివరిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q06` [semantic_paraphrase]
- **Question:** According to Pierre Bourdieu (1991), how does language function beyond communication as symbolic power and prestige?
- **Language:** `en` | **Category:** `semantic_paraphrase` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['09cfa855b4263f5d60366ce3683df8a66d24869d77d451329bcb84c39498a50b', '0b4e606a3d7a40e5a18483128e5bd5d3cc1993d26f4030818294ff68c8c96ea1', 'f980aad61d45b7c83733c326ec60d56b406b98f6c61c0ef51c10d2d78b4e9d24']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `09cfa855b4263f5d...` (Ordinal 6, Grade 2):
  > "బోర్డ్యూ (1991) భాషను కేవలం సమాచార ప్రసార సాధనంగా కాకుండా, సామాజిక ప్రతిష్ఠ, అధికారం, గుర్తింపు, సామాజిక అవకాశాలతో అనుసంధానమైన ప్రతీకాత్మక వనరుగా విశ్లేషించారు."
  - *Explanation:* Explains Bourdieu's concept that language operates beyond mere communication as social prestige, authority, identity, and opportunity.
- Chunk `f980aad61d45b7c8...` (Ordinal 0, Grade 1):
  > "బోర్డ్యూ (1991) భాషను సామాజిక ప్రతిష్ఠ, అధికారం, భాషా మూలధనంతో అనుసంధానించారు"
  - *Explanation:* పరిశోధన సారాంశంలో బోర్డ్యూ ప్రతిపాదించిన సామాజిక ప్రతిష్ఠ, అధికారం, భాషా మూలధన భావనను పేర్కొంటుంది.
- Chunk `0b4e606a3d7a40e5...` (Ordinal 13, Grade 2):
  > "బోర్డ్యూ (1991) ప్రతిపాదించిన భాషా మూలధనం భావన ఈ సంబంధాన్ని అర్థం చేసుకోవడానికి ఉపయుక్తమవుతుంది. ఒక భాషకు నిర్దిష్ట సామాజిక రంగాల్లో గుర్తింపు, ప్రతిష్ఠ, సంస్థాగత విలువ లభించినప్పుడు, ఆ భాషా సామర్థ్యం సామాజిక, విద్యా, వృత్తిపరమైన అవకాశాలను విస్తరించగలదు."
  - *Explanation:* భాషా మూలధనం ద్వారా విద్యా, వృత్తిపరమైన మరియు సామాజిక అవకాశాలు ఎలా విస్తరిస్తాయో స్పష్టం చేస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q07` [reference_keyword]
- **Question:** Under UNESCO (2025) and NEP (2020) frameworks in the table, how is the teacher's role in knowledge creation specified?
- **Language:** `en` | **Category:** `reference_keyword` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['bf34c5880d006d72a9782cd53b632e57700866875d2364b528d385ca49467e9a']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bf34c5880d006d72...` (Ordinal 15, Grade 2):
  > "తెలుగులో ఆధునిక జ్ఞాన వనరులు, పాఠ్యసామగ్రి, బోధనా సామగ్రి, పరిశోధనా వనరులను సృష్టించడం, అభివృద్ధి చేయడం."
  - *Explanation:* Cites theoretical foundations for teachers creating modern pedagogical materials in Telugu.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q08` [table_evidence]
- **Question:** तालिका के अनुसार फिशमैन (Fishman 1991) के आधार पर शिक्षकों की पहली मुख्य भूमिका 'भाषा प्रसारण' में क्या है?
- **Language:** `hi` | **Category:** `table_evidence` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['bf34c5880d006d72a9782cd53b632e57700866875d2364b528d385ca49467e9a']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bf34c5880d006d72...` (Ordinal 15, Grade 2):
  > "విద్యార్థుల్లో తెలుగు భాష నిరంతర, సందర్భోచిత వినియోగాన్ని ప్రోత్సహించడం."
  - *Explanation:* तालिका में फ़िशमैन (1991) के संदर्भ से छात्रों में तेलुगु के निरंतर उपयोग को बढ़ावा देने की भूमिका स्पष्ट है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q09` [terminology_mismatch]
- **Question:** Classroom learning లో bilingual resources ని సమన్వయపరిచి బోధన-అభ్యసన ప్రక్రియను ఎలా మెరుగుపరచవచ్చు?
- **Language:** `mixed` | **Category:** `terminology_mismatch` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['bf34c5880d006d72a9782cd53b632e57700866875d2364b528d385ca49467e9a', '39a1fff4e231cc2e7ba9a901e17296be5e9a0fca2fa15a3b8d981a913a209693', 'e53d43a3d0a3a1e18edb549668de0ba89569b8b7c3800c7444bebec36e38f5d2']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bf34c5880d006d72...` (Ordinal 15, Grade 2):
  > "తెలుగు, ఆంగ్ల భాషా వనరులను సమన్వయపరచి బోధన–అభ్యసన ప్రక్రియలో సమర్థంగా వినియోగించడం."
  - *Explanation:* గార్సియా & లీ వెయ్ ఆధారంగా తెలుగు మరియు ఆంగ్ల వనరులను సమన్వయపరిచి బోధించే విధానాన్ని నిర్ధారిస్తుంది.
- Chunk `39a1fff4e231cc2e...` (Ordinal 10, Grade 1):
  > "పఠనం, రచన, ప్రసంగం, అకడమిక్ రచన, సృజనాత్మక వ్యక్తీకరణ, ప్రజా సంభాషణ, డిజిటల్ కమ్యూనికేషన్ వంటి రంగాల్లో వినియోగావకాశాలు కల్పించాలి."
  - *Explanation:* తరగతి గదిలో అకడమిక్ రచన, డిజిటల్ కమ్యూనికేషన్ వంటి కార్యాత్మక భాషా వినియోగావకాశాలను ప్రతిపాదిస్తుంది.
- Chunk `e53d43a3d0a3a1e1...` (Ordinal 11, Grade 1):
  > "ఈ దృష్టిలో తెలుగు విద్యార్థి ఒక భావనను తెలుగులో సులభంగా గ్రహించి, దానికి సంబంధించిన ఆంగ్ల సాంకేతిక పదాన్ని నేర్చుకోవచ్చు; ఆ భావనను ద్విభాషా గ్లోసరీ, డిజిటల్ ఉదాహరణ, దృశ్య వనరు లేదా ఆంగ్ల పరిశోధనా మూలంతో అనుసంధానించవచ్చు."
  - *Explanation:* తెలుగు భావనను ఆంగ్ల సాంకేతిక పదాలు మరియు ద్విభాషా గ్లోసరీలతో అనుసంధానించే సమన్వయ వ్యూహాన్ని సూచిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `e53d43a3d0a3a1e1...` | 11 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q10` [multi_condition]
- **Question:** తెలుగు భాషా సుస్థిరత కోసం ఉపాధ్యాయుడు ఆధునిక శాస్త్రీయ విజ్ఞానాన్ని తెలుగులోకి అనువదించి విస్తరించే జ్ఞాన సృష్టికర్తగా (Knowledge Creator) మరియు పాఠశాల వెలుపల డిజిటల్ వేదికల్లో కంటెంట్ సృష్టించి విద్యార్థులకు మార్గదర్శనం చేసే డిజిటల్ భాగస్వామిగా ఏయే ప్రత్యేక బాధ్యతలను నిర్వర్తించాలి?
- **Language:** `te` | **Category:** `multi_condition` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** ['0ed39c3ee03e738bf4105f72444986c966b30702b09aa2e1a849c5e5c6fd3711', 'a0c1ed4c1e86e5b71809d690a4a140c4a7d8eca723a02f43b9b80800cea9becc']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `0ed39c3ee03e738b...` (Ordinal 9, Grade 1):
  > "ఆయన కేవలం జ్ఞానాన్ని వినియోగించే వ్యక్తిగా కాకుండా, తెలుగులో జ్ఞానాన్ని అనువదించే, వివరిస్తే, పునర్నిర్మించే, సృష్టించే జ్ఞాన మధ్యవర్తి–సృష్టికర్తగా ఎదగాల్సి ఉంటుంది."
  - *Explanation:* ఉపాధ్యాయుడు తెలుగులో జ్ఞానాన్ని అనువదించి, పునర్నిర్మించి సృష్టించే విద్యా-జ్ఞాన సృష్టికర్త పాత్రను ధృవీకరిస్తుంది (విభాగం 5.3).
- Chunk `a0c1ed4c1e86e5b7...` (Ordinal 12, Grade 1):
  > "ఈ దశలో ఉపాధ్యాయుడు కేవలం డిజిటల్ సాధనాల వినియోగదారుడిగా కాకుండా, డిజిటల్ తెలుగు వనరుల రూపకర్త, ఎంపికదారు, మార్గదర్శి, సృష్టికర్తగా కూడా ఎదగాల్సిన అవసరం ఉంది."
  - *Explanation:* డిజిటల్ పరిసరాల్లో తెలుగు వనరుల రూపకర్త, ఎంపికదారు మరియు సృష్టికర్తగా ఉపాధ్యాయుని డిజిటల్ మార్గదర్శక పాత్రను నిర్ధారిస్తుంది (విభాగం 7).

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q11` [no_evidence]
- **Question:** ఆంధ్రప్రదేశ్ మరియు తెలంగాణ పాఠశాలల్లో ఉపాధ్యాయుల సర్వీస్ పెన్షన్ నిబంధనలు మరియు నెలవారీ మూల వేతన స్కేలు వివరాలు ఏమిటి?
- **Language:** `te` | **Category:** `no_evidence` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The research paper is a sociolinguistic and pedagogical analysis of language sustainability and teacher agency; it contains no administrative service rules, pay commission scales, or pension fund calculations for government school teachers.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

#### Query `te-teach-q12` [no_evidence]
- **Question:** ఇంజనీరింగ్ కళాశాలల తెలుగు పాఠ్యపుస్తకాల కాగితపు ముద్రణ సబ్సిడీ మరియు బైండింగ్ స్పెసిఫికేషన్ల ధర ఎంత?
- **Language:** `te` | **Category:** `no_evidence` | **Target Document:** `te-teacher-sustainability`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The document focuses on pedagogical methodologies, language ideologies, and translanguaging; it contains no commercial printing specifications, paper manufacturing subsidies, or bindery cost breakdowns.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `f980aad61d45b7c8...` | 0 | 0 | Irrelevant (Grade 0) |
| `203ddf7a91bf895b...` | 1 | 0 | Irrelevant (Grade 0) |
| `1c75830c4004736d...` | 2 | 0 | Irrelevant (Grade 0) |
| `3bc37f73cfcb5a32...` | 3 | 0 | Irrelevant (Grade 0) |
| `be52b6c1fcb98cd6...` | 4 | 0 | Irrelevant (Grade 0) |
| `9ed8dcaa1109a29b...` | 5 | 0 | Irrelevant (Grade 0) |
| `09cfa855b4263f5d...` | 6 | 0 | Irrelevant (Grade 0) |
| `e916ad3841efc9f9...` | 7 | 0 | Irrelevant (Grade 0) |
| `c44d1f57ec8ea6d6...` | 8 | 0 | Irrelevant (Grade 0) |
| `0ed39c3ee03e738b...` | 9 | 0 | Irrelevant (Grade 0) |
| `39a1fff4e231cc2e...` | 10 | 0 | Irrelevant (Grade 0) |
| `e53d43a3d0a3a1e1...` | 11 | 0 | Irrelevant (Grade 0) |
| `a0c1ed4c1e86e5b7...` | 12 | 0 | Irrelevant (Grade 0) |
| `0b4e606a3d7a40e5...` | 13 | 0 | Irrelevant (Grade 0) |
| `7d2cc5dda910827a...` | 14 | 0 | Irrelevant (Grade 0) |
| `bf34c5880d006d72...` | 15 | 0 | Irrelevant (Grade 0) |
| `c77ddce41d4732ed...` | 16 | 0 | Irrelevant (Grade 0) |
| `f16f50772863be6c...` | 17 | 0 | Irrelevant (Grade 0) |
| `dd6e9a8eb5a2934e...` | 18 | 0 | Irrelevant (Grade 0) |
| `9a0e51e5300458ff...` | 19 | 0 | Irrelevant (Grade 0) |
| `c433ccc5013df716...` | 20 | 0 | Irrelevant (Grade 0) |

---

### Document: `hi-water-security` — जल पर अखिल भारतीय वार्षिक राज्य मंत्रियों के सम्मेलन में प्रधानमंत्री के वीडियो संदेश का मूल पाठ (12 Questions)

#### Query `hi-water-q01` [reference_keyword]
- **Question:** राज्यों के जल मंत्रियों के सम्मेलन में 'वॉटर विज़न at 2047' को किस यात्रा का महत्वपूर्ण आयाम बताया गया है?
- **Language:** `hi` | **Category:** `reference_keyword` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['cb0436a16c8e125556330dee96050a0a9d30b6d081d4442b8d603930796a7bb2']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `cb0436a16c8e1255...` (Ordinal 0, Grade 2):
  > "'वॉटर विज़न at 2047' अगले 25 वर्षों की अमृत यात्रा का एक महत्वपूर्ण आयाम है।"
  - *Explanation:* पुष्टि करता है कि 'वॉटर विज़न at 2047' अगले 25 वर्षों की अमृत यात्रा का महत्वपूर्ण आयाम है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q02` [numerical_date]
- **Question:** जल संरक्षण अभियान के तहत देश के प्रत्येक जिले में कितने अमृत सरोवर बनाए जा रहे हैं और संबोधन तक लगभग कितने बन चुके थे?
- **Language:** `hi` | **Category:** `numerical_date` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['3aea63468d2f5ed75cc1b9db0f2fd8b85089076b6aab4216f4a8cb308abfca4c']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `3aea63468d2f5ed7...` (Ordinal 2, Grade 2):
  > "देश हर जिले में 75 अमृत सरोवर बना रहा है। आपने भी अपने राज्य में इसमें काफी कुछ काम किया हैं। इतने कम समय में 25 हजार अमृत सरोवर बन भी चुके हैं।"
  - *Explanation:* स्पष्ट करता है कि हर जिले में 75 अमृत सरोवर का लक्ष्य है और 25 हजार सरोवर बन चुके थे।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q03` [reference_keyword]
- **Question:** प्रधानमंत्री कृषि सिंचाई योजना के अंतर्गत 'Per Drop More Crop' अभियान के तहत देश में कितनी जमीन माइक्रो-इरिगेशन के दायरे में लाई जा चुकी है?
- **Language:** `hi` | **Category:** `reference_keyword` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['d20b780b1f37c9a29321c4eb8fcc837221e19e0cdfaed8ffe463adc7ccb37242']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `d20b780b1f37c9a2...` (Ordinal 4, Grade 2):
  > "प्रधानमंत्री कृषि सिंचाई योजना के तहत सभी राज्यों में तेजी से काम हो रहा है। इसके अंतर्गत Per Drop More Crop अभियान की शुरुआत की गई थी। इस स्कीम के तहत देश में अब तक 70 लाख हेक्टेयर से ज्यादा जमीन माइक्रो-इरिगेशन के दायरे में लाई जा चुकी है।"
  - *Explanation:* पुष्टि करता है कि 70 लाख हेक्टेयर से अधिक भूमि माइक्रो-इरिगेशन के अंतर्गत लाई जा चुकी है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q04` [semantic_paraphrase]
- **Question:** जल संरक्षण अभियानों में जनता और सामाजिक संगठनों को जोड़ने से किस प्रकार की भावना और जागरूकता विकसित होती है?
- **Language:** `hi` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['42de3b7edead1192f55d5f2b728c840d7457e89b9c02897e218add1d7d886408']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `42de3b7edead1192...` (Ordinal 1, Grade 2):
  > "जब किसी अभियान से जनता जुड़ी रहती है, तो उसे कार्य की गंभीरता का पता चलता है। उसके सामर्थ्य का पता चलता है, उसके स्केल का पता चलता है, संसाधन कितने लगते है उसका पता चलता है। इससे जनता में जब ये सब देखते है involve होते हैं तो इस प्रकार की योजना हो, या अभियान हो एक Sense of Ownership आती है।"
  - *Explanation:* जनता के जुड़ने से कार्य की गंभीरता और 'सेंस ऑफ ओनरशिप' विकसित होने का वर्णन करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q05` [semantic_paraphrase]
- **Question:** जल प्रबंधन में सर्कुलर इकॉनॉमी और शोधित पानी (Treated Water) के पुनर्चक्रण का क्या महत्व है?
- **Language:** `hi` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['1a9414ae1ad36b6ef98d7f5bb8f2d411d355ad86e589d0732079ffa60c3f7469']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `1a9414ae1ad36b6e...` (Ordinal 6, Grade 2):
  > "इस बजट में सरकार ने सर्कुलर इकॉनॉमी पर बहुत जोर दिया है। जल संरक्षण के क्षेत्र में भी सर्कुलर इकॉनॉमी की बड़ी भूमिका है। जब treated water को re-use किया जाता है, fresh water को conserve किया जाता है, तो उससे पूरे इको-सिस्टम को बहुत लाभ होता है।"
  - *Explanation:* सर्कुलर इकॉनॉमी के तहत ट्रीटेड वॉटर के पुनर्उपयोग से इकोसिस्टम को होने वाले लाभ को समझाता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q06` [semantic_paraphrase]
- **Question:** What is the central objective of the Atal Bhujal Sanrakshan Yojana initiated for groundwater conservation?
- **Language:** `en` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['9447ac89139892c3a472dc9932dac25ae0703adff6516c8a6bd0662c9ce3c313']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `9447ac89139892c3...` (Ordinal 5, Grade 2):
  > "जल संरक्षण के लिए केंद्र ने अटल भूजल संरक्षण योजना को शुरूआत की है। ये एक संवेदनशील अभियान है, और इसे उतनी ही संवेदनशीलता से आगे बढ़ाने की जरूरत है।"
  - *Explanation:* Explains that Atal Bhujal Sanrakshan Yojana is a sensitive central government campaign dedicated to groundwater conservation.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q07` [reference_keyword]
- **Question:** How can technologies like geo-sensing and geo-mapping aid the water sector in conjunction with startups?
- **Language:** `en` | **Category:** `reference_keyword` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['39145f50c4e4c1435139f9a7c74c900db17905e4a450e9701f490ed2833965c3']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `39145f50c4e4c143...` (Ordinal 3, Grade 2):
  > "इंडस्ट्री को, और खासकर स्टार्टअप्स को साथ जोड़ना होगा। जियो-सेन्सिंग और जियो मैपिंग जैसी तकनीकों से हमें इस दिशा में काफी मदद मिल सकती है।"
  - *Explanation:* Confirms that integrating geo-sensing and geo-mapping with startups and industry provides valuable support for water planning.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q08` [semantic_paraphrase]
- **Question:** స్వచ్ఛ భారత్ అభియాన్ తరహాలోనే నీటి సంరక్షణలో ప్రజల భాగస్వామ్యాన్ని (జన-భాగీదారి) ఎలా పెంపొందించాలని ప్రధాని సూచించారు?
- **Language:** `te` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['42de3b7edead1192f55d5f2b728c840d7457e89b9c02897e218add1d7d886408']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `42de3b7edead1192...` (Ordinal 1, Grade 2):
  > "जब किसी अभियान से जनता जुड़ी रहती है, तो उसे कार्य की गंभीरता का पता चलता है। उसके सामर्थ्य का पता चलता है, उसके स्केल का पता चलता है, संसाधन कितने लगते है उसका पता चलता है। इससे जनता में जब ये सब देखते है involve होते हैं तो इस प्रकार की योजना हो, या अभियान हो एक Sense of Ownership आती है।"
  - *Explanation:* ప్రజా భాగస్వామ్యం ద్వారా ప్రజల్లో బాధ్యతాయుతమైన యాజమాన్య భావన (Sense of Ownership) ఏర్పడుతుందని స్పష్టం చేస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q09` [terminology_mismatch]
- **Question:** Water management में start-ups और geo-mapping technology को जोड़ने से surveillance और planning में क्या सुधार हो सकता है?
- **Language:** `mixed` | **Category:** `terminology_mismatch` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['39145f50c4e4c1435139f9a7c74c900db17905e4a450e9701f490ed2833965c3']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `39145f50c4e4c143...` (Ordinal 3, Grade 2):
  > "इंडस्ट्री को, और खासकर स्टार्टअप्स को साथ जोड़ना होगा। जियो-सेन्सिंग और जियो मैपिंग जैसी तकनीकों से हमें इस दिशा में काफी मदद मिल सकती है।"
  - *Explanation:* वॉटर सेक्टर में स्टार्टअप्स और नई तकनीकों को जोड़ने से नए विचारों और समाधानों के आने की पुष्टि करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q10` [multi_condition]
- **Question:** जल संरक्षण के लिए राज्यों के सामूहिक प्रयास और तेजी से बढ़ते शहरीकरण में सीवेज नियोजन की अग्रिम तैयारी क्यों आवश्यक है?
- **Language:** `hi` | **Category:** `multi_condition` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** ['cb0436a16c8e125556330dee96050a0a9d30b6d081d4442b8d603930796a7bb2', '23506d933c54410b02e7e2a95655bd152c6df2f89b854a6201d045c20658248e']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `cb0436a16c8e1255...` (Ordinal 0, Grade 1):
  > "जल संरक्षण के लिए राज्यों के प्रयास, देश के सामूहिक लक्ष्यों को प्राप्त करने में बहुत सहायक होंगे। ऐसे में, 'वॉटर विज़न at 2047' अगले 25 वर्षों की अमृत यात्रा का एक महत्वपूर्ण आयाम है।"
  - *Explanation:* सामूहिक लक्ष्यों की प्राप्ति में राज्यों के प्रयासों और वॉटर विज़न 2047 के महत्व को दर्शाता है।
- Chunk `23506d933c54410b...` (Ordinal 7, Grade 1):
  > "urbanization बहुत तेजी से बढ़ रहा हैं। बहुत तेजी से हमारी आब़ादी urbanization की दिशा में बढ़ने वाली हैं। Urban Development इनता तेजी से होता है तो पानी के विषय में अभी से सोचना पड़ेगा। सीवेज की व्यवस्थाएं अभी से सोचनी पड़ेगी।"
  - *Explanation:* शहरीकरण की गति को देखते हुए सीवेज और जल शोधन की अग्रिम व्यवस्था पर जोर देता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 1 | *Partially Relevant (Grade 1)* — Supporting context |

---

#### Query `hi-water-q11` [no_evidence]
- **Question:** कावेरी और कृष्णा नदी जल विवाद पर अंतर्राज्यीय न्यायाधिकरण (Tribunal) द्वारा निर्धारित वित्तीय जुर्माने के नियम क्या हैं?
- **Language:** `hi` | **Category:** `no_evidence` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The conference address focuses broadly on national cooperative federalism, Amrit Sarovars, water budgeting, and public awareness; it contains no specific discussion of inter-state river tribunal disputes, legal verdicts, or monetary penalty rules for the Cauvery or Krishna river basins.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-water-q12` [no_evidence]
- **Question:** तटीय क्षेत्रों में समुद्री जल को मीठा बनाने वाले विलवणीकरण संयंत्रों (Desalination Plants) की प्रति घन मीटर बिजली खपत और निर्माण लागत क्या है?
- **Language:** `hi` | **Category:** `no_evidence` | **Target Document:** `hi-water-security`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The speech discusses watershed management, micro-irrigation, municipal sewage recycling, and rainwater storage; it does not cover seawater reverse-osmosis desalination engineering, unit energy consumption, or industrial plant construction costs.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `cb0436a16c8e1255...` | 0 | 0 | Irrelevant (Grade 0) |
| `42de3b7edead1192...` | 1 | 0 | Irrelevant (Grade 0) |
| `3aea63468d2f5ed7...` | 2 | 0 | Irrelevant (Grade 0) |
| `39145f50c4e4c143...` | 3 | 0 | Irrelevant (Grade 0) |
| `d20b780b1f37c9a2...` | 4 | 0 | Irrelevant (Grade 0) |
| `9447ac89139892c3...` | 5 | 0 | Irrelevant (Grade 0) |
| `1a9414ae1ad36b6e...` | 6 | 0 | Irrelevant (Grade 0) |
| `23506d933c54410b...` | 7 | 0 | Irrelevant (Grade 0) |

---

### Document: `hi-metrology` — दिल्ली में आयोजित नेशनल मेट्रोलॉजी कान्कलेव के अवसर पर प्रधानमंत्री के उद्घाटन भाषण का मूल पाठ (12 Questions)

#### Query `hi-metro-q01` [reference_keyword]
- **Question:** राष्ट्रीय भौतिक प्रयोगशाला (NPL) के प्लेटिनम जुबली समारोह में राष्ट्र को कौन-से दो प्रमुख वैज्ञानिक मानक समर्पित किए गए?
- **Language:** `hi` | **Category:** `reference_keyword` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['e0b7659e6e18a40dfe21087a32639392302b84e7623362887f3c9804b1057336']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `e0b7659e6e18a40d...` (Ordinal 0, Grade 2):
  > "National Atomic Time-scale और 'भारतीय निर्देशक द्रव्य प्रणाली' राष्ट्र को समर्पित कर रहे हैं, और साथ ही देश की पहली National Environmental Standards Laboratory का शिलान्यास भी हुआ है।"
  - *Explanation:* नेशनल एटॉमिक टाइमस्केल மற்றும் భారతీయ నిర్దేశక ద్రవ్య సమర్పణను నిర్ధారిస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q02` [numerical_date]
- **Question:** नेशनल एटॉमिक टाइमस्केल की सटीकता कितनी है और भारतीय मानक समय अंतरराष्ट्रीय मानक समय के कितने करीब मेल खाता है?
- **Language:** `hi` | **Category:** `numerical_date` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['b79aa6e436040f2cd2b6c72085e8b3bd967181f205da399fe924a4359902c0ed']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `b79aa6e436040f2c...` (Ordinal 5, Grade 2):
  > "2.8 Nano-second  का ये एकयूरेसी लेवल हासिल करना, अपने आप में बहुत बड़ा सामर्थ्य है। अब International Standard Time को हमारा Indian Standard Time 3 नेनोसेकंड से भी कम की एकयूरेसी लेवल से match कर रहा है।"
  - *Explanation:* 2.8 नैनो-सेकंड सटीकता और अंतरराष्ट्रीय समय के साथ 3 नैनो-सेकंड से कम अंतर को प्रमाणित करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q03` [reference_keyword]
- **Question:** नेशनल एनवायरनमेंटल स्टैंडर्ड्स लेबोरेटरी की स्थापना से वायु गुणवत्ता और उत्सर्जन मापन में क्या लाभ होगा?
- **Language:** `hi` | **Category:** `reference_keyword` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['24125baf138643f64c3729a00bddf3f601e0682d90fea8c844e78e8519a80576']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `24125baf138643f6...` (Ordinal 6, Grade 2):
  > "आज इसमें भी आत्मनिर्भरता के लिए हमने एक बड़ा कदम उठाया है। इससे भारत में प्रदूषण से निपटने के लिए ज्यादा सस्ते और प्रभावी सिस्टम तो विकसित ही होंगे,  साथ में air quality और एमीशन से जुड़ी Technology के Global Market में भी भारत की हिस्सेदारी बढ़ जाएगी।"
  - *Explanation:* प्रदूषण से निपटने के सस्ते सिस्टम और वैश्विक बाजार में हिस्सेदारी बढ़ने का लाभ बताता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q04` [semantic_paraphrase]
- **Question:** मेट्रोलोजी (मापने-नापने की साइंस) को आधुनिकता की आधारशिला और वैश्विक साख का आधार क्यों कहा गया है?
- **Language:** `hi` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['63ff39de278baccca5391f207739c01a6e60a6ff2c5324b9b43027ffc2a69b43']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `63ff39de278baccc...` (Ordinal 3, Grade 2):
  > "जितनी विश्वसनीय मेट्रोलोजी जिस देश की होगी, उस देश की विश्वसनीयता दुनिया में उतनी ही ज्यादा होगी।"
  - *Explanation:* माप-तोल के विज्ञान को देश की विश्वसनीयता और साख के आधार के रूप में स्थापित करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q05` [semantic_paraphrase]
- **Question:** साइंस, टेक्नोलॉजी और इंडस्ट्री के बीच 'Value creation cycle' किस प्रकार एक दूसरे को गति प्रदान करता है?
- **Language:** `hi` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['b79aa6e436040f2cd2b6c72085e8b3bd967181f205da399fe924a4359902c0ed']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `b79aa6e436040f2c...` (Ordinal 5, Grade 2):
  > "ये Science, Technology और Industry का 'Value creation cycle' है। साइन्स से कोई आविष्कार होता है, तो उसी के प्रकाश में technology विकसित होती है और Technology से इंडस्ट्री खड़ी होती है, नए उत्पाद तैयार होते हैं,"
  - *Explanation:* साइंस से टेक्नोलॉजी और इंडस्ट्री के पूर्ण वैल्यू क्रिएशन चक्र का वर्णन करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q06` [semantic_paraphrase]
- **Question:** How does the certified reference material Bharatiya Nirdeshak Dravya assist Indian industry in quality control?
- **Language:** `en` | **Category:** `semantic_paraphrase` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['bd5ca9d987b0304053d4b4860b926b5ff3a0ac0d2ba3be2b8f8fbdbbd53e1a19']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bd5ca9d987b03040...` (Ordinal 4, Grade 2):
  > "भारतीय निर्देशक द्रव्य का  लोकार्पण किया गया है, ये हमारे उद्योग जगत को Quality Products बनाने के लिए प्रोत्साहित करेगा।"
  - *Explanation:* Explains that Bharatiya Nirdeshak Dravya encourages and enables domestic industry to build quality products conforming to strict standards.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q07` [numerical_date]
- **Question:** According to the address, what ranks does India hold in global innovation rankings and peer-reviewed science publications?
- **Language:** `en` | **Category:** `numerical_date` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['92affeacd113152142cdb1db7f4b08855d3c0e1d4c00c7d3fc31996919f92aca']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `92affeacd1131521...` (Ordinal 8, Grade 2):
  > "आज भारत ग्लोबल इनोवेशन रैंकिंग में दुनिया के टॉप 50 देशों में पहुँच गया है। देश में आज बेसिक रिसर्च पर भी ज़ोर दिया जा रहा है और पीयर-reviewed science and engineering publications की संख्या में भारत दुनिया के टॉप 3 देशों में है।"
  - *Explanation:* Confirms India reached top 50 in Global Innovation ranking and 3rd rank in peer-reviewed science/engineering publications.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q08` [reference_keyword]
- **Question:** స్వదేశీ సాంకేతిక పరిజ్ఞానంతో భారతదేశం సాధించిన నావిక్ (NavIC) నావిగేషన్ వ్యవస్థ విజయాన్ని ప్రధాని ఎలా ప్రస్తావించారు?
- **Language:** `te` | **Category:** `reference_keyword` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['bd5ca9d987b0304053d4b4860b926b5ff3a0ac0d2ba3be2b8f8fbdbbd53e1a19']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `bd5ca9d987b03040...` (Ordinal 4, Grade 2):
  > "आज भारत दुनिया के उन देशों में है जिनके पास अपना नैविगेशन सिस्टम है। नाविक से भारत ने ये उपलब्धि हासिल करके दिखाई है।"
  - *Explanation:* నావిక్ ద్వారా భారతదేశం సొంత నావిగేషన్ వ్యవస్థ కలిగిన దేశాల సరసన నిలిచిందని ప్రస్తావించిన విషయాన్ని స్పష్టం చేస్తుంది.

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 2 | **Highly Relevant (Grade 2)** — Direct answer |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q09` [terminology_mismatch]
- **Question:** Indian youth के लिए scientific innovation को institutionalize करने और intellectual property को सुरक्षित करने का क्या महत्व है?
- **Language:** `mixed` | **Category:** `terminology_mismatch` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['17c35ff83e6d8606e92a7b3235f14c2bbe23bc0994e85f9c8eeab28642eaab91']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `17c35ff83e6d8606...` (Ordinal 9, Grade 2):
  > "आज भारत के युवाओं के पास रिसर्च और इनोवेशन में असीम संभावनाएं हैं। लेकिन आज हमारे लिए जितना इनोवेशन क्रिटिकल है, उतना ही महत्वपूर्ण है innovation को institutionalize करना। ये  कैसे हो, intellectual property की सुरक्षा कैसे हो, ये भी आज हमारे युवाओं को सीखना है।"
  - *Explanation:* इनोवेशन को संस्थागत बनाने और बौद्धिक संपदा पेटेंट अधिकारों की सुरक्षा के महत्व को रेखांकित करता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 2 | **Highly Relevant (Grade 2)** — Direct answer |

---

#### Query `hi-metro-q10` [multi_condition]
- **Question:** वैश्विक स्तर पर 'Brand India' की साख मजबूत करने और 'Made in India' उत्पादों की विश्वसनीयता में MSMEs की क्या भूमिका है?
- **Language:** `hi` | **Category:** `multi_condition` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** ['63ff39de278baccca5391f207739c01a6e60a6ff2c5324b9b43027ffc2a69b43', 'bd5ca9d987b0304053d4b4860b926b5ff3a0ac0d2ba3be2b8f8fbdbbd53e1a19']
- **No Evidence:** `False`

**Evidence Quotes:**
- Chunk `63ff39de278baccc...` (Ordinal 3, Grade 1):
  > "Made In India की न केवल ग्लोबल डिमांड हो बल्कि ग्लोबल acceptance भी हो, हमें ये सुनिश्चित करना है। हमें Brand India को Quality, Credibility के मजबूत स्तंभों पर और मजबूत बनाना है।"
  - *Explanation:* मेड इन इंडिया की ग्लोबल डिमांड और एक्सेप्टेंस सुनिश्चित करने तथा ब्रांड इंडिया की नई पहचान बनाने की बात कहता है।
- Chunk `bd5ca9d987b03040...` (Ordinal 4, Grade 1):
  > "इससे हमारे MSMEs सेक्टर को विशेष लाभ होगा। क्योंकि बाहर की जो बड़ी मैन्युफेक्चरिंग कंपनियां भारत आ रही हैं, उनको यहीं पर International Standard की लोकल सप्लाई चेन मिलेगी।"
  - *Explanation:* लोकल सप्लाई चेन और एमएसएमई सेक्टर के लाभ को जोड़ता है।

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `bd5ca9d987b03040...` | 4 | 1 | *Partially Relevant (Grade 1)* — Supporting context |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q11` [no_evidence]
- **Question:** राष्ट्रीय भौतिक प्रयोगशाला (NPL) के वैज्ञानिकों के सातवें वेतन आयोग के अंतर्गत स्वीकृत भत्तों और वार्षिक पेंशन फंड का बजट क्या है?
- **Language:** `hi` | **Category:** `no_evidence` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The speech addresses metrological standards, scientific self-reliance, intellectual property culture, and national quality infrastructure; it contains no budgetary disclosures regarding staff salary scales, pay commission allowances, or institutional pension funds.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

#### Query `hi-metro-q12` [no_evidence]
- **Question:** सुपरकंडक्टिंग क्वांटम प्रोसेसर चिप्स के निर्माण हेतु सब-केल्विन क्रायोजेनिक डाइल्यूशन रेफ्रिजरेटर की तकनीकी विशिष्टताएं क्या हैं?
- **Language:** `hi` | **Category:** `no_evidence` | **Target Document:** `hi-metrology`
- **Expected Relevant Chunk IDs:** []
- **No Evidence:** `True` (Reason: The conclave address celebrates the national atomic timescale, certified reference materials, and environmental standards laboratory; it contains no engineering specifications, thermodynamic operating limits, or vendor details for sub-kelvin quantum cryogenic refrigeration equipment.)

**Chunk Relevance Judgments:**
| Chunk ID | Ordinal | Relevance Grade | Assessment |
|---|:---:|:---:|---|
| `e0b7659e6e18a40d...` | 0 | 0 | Irrelevant (Grade 0) |
| `e857bbbc0b4c236c...` | 1 | 0 | Irrelevant (Grade 0) |
| `6954018bf63cdf96...` | 2 | 0 | Irrelevant (Grade 0) |
| `63ff39de278baccc...` | 3 | 0 | Irrelevant (Grade 0) |
| `bd5ca9d987b03040...` | 4 | 0 | Irrelevant (Grade 0) |
| `b79aa6e436040f2c...` | 5 | 0 | Irrelevant (Grade 0) |
| `24125baf138643f6...` | 6 | 0 | Irrelevant (Grade 0) |
| `4ea3d7ad01917ef2...` | 7 | 0 | Irrelevant (Grade 0) |
| `92affeacd1131521...` | 8 | 0 | Irrelevant (Grade 0) |
| `17c35ff83e6d8606...` | 9 | 0 | Irrelevant (Grade 0) |

---

