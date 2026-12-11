# Human review workbook: multilingual-realistic-v1

> Human review of all 72 questions was reported complete by the user. Current status: human_reviewed, NOT approved. Reviewer names and review dates remain unspecified. Original draft records are retained below each current review record.

Original dataset: [multilingual-realistic-v1.json](multilingual-realistic-v1.json).
Full fictional source corpus: [multilingual-realistic-v1-corpus.md](multilingual-realistic-v1-corpus.md).
Original draft dataset SHA-256: `ef7a510f7d348db9107737e571d635cca01803cf0d431510c3d612077af5786f`.

72 questions: 18 English, 18 Telugu, 18 Hindi, 18 mixed-language. All source documents are English. Telugu, Hindi and mixed-language questions therefore require cross-language interpretation.

## Instructions and review checklist

The checklists and blank correction fields below are retained from the original workbook; their unfilled boxes do not override the recorded human_reviewed status. No individual checklist responses were supplied. Three metric-facing grades changed; one additional Grade 1 abstention-context decision is excluded from answer metrics. The three retention discussion entries refer to two unique query/chunk pairs.

Current dataset SHA-256: `be43d024a5a804b74c3d17783dcc510bdbbe48cd3163d43d122e24e74fc6f962`.

Read each selected document and all four candidate passages. Grades are 0 = irrelevant, 1 = partially relevant, 2 = highly relevant. Positive judgments contain exact evidence and explanations copied from the dataset. Grade-0 passages are shown as context, not asserted supporting evidence. Blank fields below are for proposed corrections only; completing them does not automatically update the dataset.

- [ ] Natural language and grammar are appropriate.
- [ ] Translation and cross-language meaning are accurate.
- [ ] The question is understandable and unambiguous.
- [ ] The expected evidence actually answers the question, including conditions and exceptions.
- [ ] No additional relevant passages are missing.
- [ ] A no-evidence question genuinely has no answer in its selected document.
- [ ] Relevance grades are appropriate and consistent.

For no-evidence questions, inspect the entire document; absence cannot be demonstrated by a supporting quotation. Record uncertainty rather than inferring an answer from general knowledge. Do not treat automated validation as human approval.

## Language sections

- [English](#english)
- [Telugu](#telugu)
- [Hindi](#hindi)
- [Mixed-language](#mixed-language)

## English

18 human-reviewed questions. Current decisions precede the preserved original draft records.

### academic-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 2 | 2 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 0 | 0 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 0 | 1 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 0 | 0 |

**Current expected answer-supporting IDs:** `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`, `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

- **grade_correction — academic-c3: 0 → 1.** The credit-classification table partially supports the graduation-credit requirement but does not establish the minimum CGPA.

**Added exact answer-supporting evidence:**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

The credit-classification table partially supports the graduation-credit requirement but does not establish the minimum CGPA.

Source reference: `{"path": "multilingual-realistic-v1-corpus.md", "start": 675, "end": 810}`.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Under AR-27, what minimum credits and CGPA do I need to graduate?

**Expected relevant chunk IDs**

- `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

**Judgments and source passages**

#### academic-c1 — grade 2

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### academic-c2 — grade 0

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c3 — grade 0

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c4 — grade 0

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### academic-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 0 | 0 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 0 | 0 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 2 | 2 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 0 | 0 |

**Current expected answer-supporting IDs:** `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

How many credits must come from programme electives rather than open electives?

**Expected relevant chunk IDs**

- `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

**Judgments and source passages**

#### academic-c1 — grade 0

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c2 — grade 0

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c3 — grade 2

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### academic-c4 — grade 0

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 0 | 0 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 0 | 0 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 0 | 0 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 2 | 2 |

**Current expected answer-supporting IDs:** `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What are the separate deadlines for medical condonation and regular exam registration?

**Expected relevant chunk IDs**

- `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

**Judgments and source passages**

#### examinations-c1 — grade 0

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c2 — grade 0

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c3 — grade 0

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c4 — grade 2

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 2 | 2 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 0 | 1 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 0 | 0 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 0 | 0 |

**Current expected answer-supporting IDs:** `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`, `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

- **grade_correction — scholarship-c2: 0 → 1.** The disability exception qualifies the normal marks threshold while retaining the income ceiling; it is partially relevant to eligibility limits.

**Added exact answer-supporting evidence:**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

The disability exception qualifies the normal marks threshold while retaining the income ceiling; it is partially relevant to eligibility limits.

Source reference: `{"path": "multilingual-realistic-v1-corpus.md", "start": 2465, "end": 2741}`.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What marks and household income limits apply to SCH-09?

**Expected relevant chunk IDs**

- `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

**Judgments and source passages**

#### scholarship-c1 — grade 2

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### scholarship-c2 — grade 0

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c3 — grade 0

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c4 — grade 0

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 0 | 0 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 0 | 0 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 2 | 2 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 0 | 0 |

**Current expected answer-supporting IDs:** `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What is the combined annual ceiling for tuition support and the book allowance?

**Expected relevant chunk IDs**

- `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

**Judgments and source passages**

#### scholarship-c1 — grade 0

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c2 — grade 0

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c3 — grade 2

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### scholarship-c4 — grade 0

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 0 | 0 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 0 | 0 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 0 | 0 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 2 | 2 |

**Current expected answer-supporting IDs:** `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

When do applications close, and what are the internship start and end dates?

**Expected relevant chunk IDs**

- `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

**Judgments and source passages**

#### internship-c1 — grade 0

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c2 — grade 0

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c3 — grade 0

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c4 — grade 2

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 2 | 2 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 0 | 0 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 0 | 0 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 0 | 0 |

**Current expected answer-supporting IDs:** `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What does GS-31 pay for, and what are its normal age and income limits?

**Expected relevant chunk IDs**

- `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

**Judgments and source passages**

#### scheme-c1 — grade 2

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### scheme-c2 — grade 0

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c3 — grade 0

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c4 — grade 0

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 0 | 0 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 0 | 0 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 2 | 2 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 0 | 0 |

**Current expected answer-supporting IDs:** `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Which training track has the highest fee-support ceiling, and what is that amount?

**Expected relevant chunk IDs**

- `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

**Judgments and source passages**

#### scheme-c1 — grade 0

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c2 — grade 0

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c3 — grade 2

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### scheme-c4 — grade 0

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 0 | 0 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 0 | 0 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 0 | 0 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 2 | 2 |

**Current expected answer-supporting IDs:** `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

When must the offer be accepted, and what is the deadline to request deferred joining?

**Expected relevant chunk IDs**

- `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

**Judgments and source passages**

#### offer-c1 — grade 0

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c2 — grade 0

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c3 — grade 0

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c4 — grade 2

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 2 | 2 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 0 | 0 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 0 | 0 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 0 | 0 |

**Current expected answer-supporting IDs:** `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Under RP-08, what is measured and how many volunteers are planned?

**Expected relevant chunk IDs**

- `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

**Judgments and source passages**

#### research-c1 — grade 2

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### research-c2 — grade 0

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c3 — grade 0

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c4 — grade 0

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 0 | 0 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 0 | 0 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 2 | 2 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 0 | 0 |

**Current expected answer-supporting IDs:** `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

How many participants are assigned to each message, and for how long are they observed?

**Expected relevant chunk IDs**

- `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

**Judgments and source passages**

#### research-c1 — grade 0

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c2 — grade 0

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c3 — grade 2

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### research-c4 — grade 0

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 0 | 0 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 0 | 0 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 0 | 0 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 2 | 2 |

**Current expected answer-supporting IDs:** `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

When is the first data inventory due, and how soon must a suspected exposure be reported?

**Expected relevant chunk IDs**

- `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

**Judgments and source passages**

#### policy-c1 — grade 0

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c2 — grade 0

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c3 — grade 0

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c4 — grade 2

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 2 | 2 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 0 | 0 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 0 | 0 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 0 | 0 |

**Current expected answer-supporting IDs:** `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Which FS-12 charge is a one-time refundable payment rather than recurring tuition?

**Expected relevant chunk IDs**

- `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

**Judgments and source passages**

#### fees-c1 — grade 2

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### fees-c2 — grade 0

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c3 — grade 0

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c4 — grade 0

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 0 | 0 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 0 | 0 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 2 | 2 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 0 | 0 |

**Current expected answer-supporting IDs:** `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What is the admission total, and how much of it is the refundable deposit?

**Expected relevant chunk IDs**

- `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

**Judgments and source passages**

#### fees-c1 — grade 0

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c2 — grade 0

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c3 — grade 2

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### fees-c4 — grade 0

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 0 | 0 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 0 | 0 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 0 | 0 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 2 | 2 |

**Current expected answer-supporting IDs:** `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What are the deadlines for reporting a clash and requesting a laboratory-group change?

**Expected relevant chunk IDs**

- `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

**Judgments and source passages**

#### calendar-c1 — grade 0

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c2 — grade 0

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c3 — grade 0

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c4 — grade 2

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 2 | 2 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 0 | 0 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 0 | 0 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 0 | 0 |

**Current expected answer-supporting IDs:** `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** reference_keyword
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Under ADM-41, which document proves enrolment rather than listing grades?

**Expected relevant chunk IDs**

- `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

**Judgments and source passages**

#### circular-c1 — grade 2

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### circular-c2 — grade 0

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c3 — grade 0

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c4 — grade 0

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 0 | 0 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 0 | 0 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 2 | 2 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 0 | 0 |

**Current expected answer-supporting IDs:** `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** table_evidence
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

What fee and normal processing time apply to one transcript set?

**Expected relevant chunk IDs**

- `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

**Judgments and source passages**

#### circular-c1 — grade 0

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c2 — grade 0

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c3 — grade 2

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### circular-c4 — grade 0

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 0 | 0 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 0 | 0 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 0 | 0 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 2 | 2 |

**Current expected answer-supporting IDs:** `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** en (English)
- **Category:** numerical_date
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

How much advance notice is required for three consecutive annual-leave days?

**Expected relevant chunk IDs**

- `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

**Judgments and source passages**

#### employment-c1 — grade 0

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c2 — grade 0

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c3 — grade 0

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c4 — grade 2

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

## Telugu

18 human-reviewed questions. Current decisions precede the preserved original draft records.

### academic-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 0 | 0 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 2 | 2 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 0 | 0 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 0 | 0 |

**Current expected answer-supporting IDs:** `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఒక తప్పిన ఓపెన్ ఎలెక్టివ్ బదులు ఇంకో కోర్సు తీసుకుంటే పాత ఫెయిల్ రికార్డు పోతుందా?

**Expected relevant chunk IDs**

- `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

**Judgments and source passages**

#### academic-c1 — grade 0

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c2 — grade 2

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### academic-c3 — grade 0

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c4 — grade 0

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### academic-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 0 | 0 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 0 | 0 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 0 | 0 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

హాస్టల్ గదిలో ఎంతమంది విద్యార్థులు ఉండాలి?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### academic-c1 — grade 0

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c2 — grade 0

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c3 — grade 0

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c4 — grade 0

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 1 | 1 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 1 | 2 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 0 | 0 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 0 | 0 |

**Current expected answer-supporting IDs:** `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`, `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

- **grade_correction — examinations-c2: 1 → 2.** The explicit prohibition on condonation below 65% directly resolves the 64% attendance case.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

నా ఒక కోర్సులో 64% హాజరు ఉంది. సెమిస్టర్ సగటు 80% ఉన్నా ఆ కోర్సుకు పరీక్ష రాయవచ్చా?

**Expected relevant chunk IDs**

- `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`
- `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

**Judgments and source passages**

#### examinations-c1 — grade 1

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### examinations-c2 — grade 1

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### examinations-c3 — grade 0

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c4 — grade 0

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 0 | 0 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 2 | 2 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 0 | 0 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 0 | 0 |

**Current expected answer-supporting IDs:** `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

పుస్తకాల కోసం చిన్న గ్రాంట్ తీసుకుంటున్నాను. అందువల్ల ఈ స్కాలర్‌షిప్‌కు అనర్హుడిని అవుతానా?

**Expected relevant chunk IDs**

- `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

**Judgments and source passages**

#### scholarship-c1 — grade 0

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c2 — grade 2

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### scholarship-c3 — grade 0

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c4 — grade 0

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 0 | 0 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 0 | 0 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 0 | 0 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఎంపికైన విద్యార్థులకు ల్యాప్‌టాప్ ఏ కంపెనీది ఇస్తారు?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### scholarship-c1 — grade 0

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c2 — grade 0

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c3 — grade 0

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c4 — grade 0

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 1 | 1 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 1 | 1 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 0 | 0 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 0 | 0 |

**Current expected answer-supporting IDs:** `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`, `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

మూడో సంవత్సరం ఎలక్ట్రానిక్స్‌లో 7.2 సీజీపీఏ, బ్యాక్‌లాగ్‌లు లేవు. కాలేజీ నామినేషన్ లేకుండా ఫారం మాత్రమే పంపితే సరిపోతుందా?

**Expected relevant chunk IDs**

- `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`
- `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

**Judgments and source passages**

#### internship-c1 — grade 1

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### internship-c2 — grade 1

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### internship-c3 — grade 0

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c4 — grade 0

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 0 | 0 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 2 | 2 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 0 | 0 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 0 | 0 |

**Current expected answer-supporting IDs:** `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఇంతకుముందు చిన్న వర్క్‌షాప్ చేశాను. దానిని అప్రెంటిస్‌షిప్‌గా పరిగణించి నన్ను తిరస్కరిస్తారా?

**Expected relevant chunk IDs**

- `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

**Judgments and source passages**

#### scheme-c1 — grade 0

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c2 — grade 2

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### scheme-c3 — grade 0

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c4 — grade 0

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 0 | 0 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 0 | 0 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 0 | 0 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఈ పథకానికి జాతీయ గుర్తింపు కార్డు యొక్క ఏ చివరి నాలుగు అంకెలు అవసరం?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### scheme-c1 — grade 0

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c2 — grade 0

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c3 — grade 0

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c4 — grade 0

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 1 | 1 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 1 | 1 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 0 | 0 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 0 | 0 |

**Current expected answer-supporting IDs:** `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`, `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

డిగ్రీ పూర్తి కాలేదు. ఆఫర్ అంగీకరిస్తే షరతు తొలగిపోతుందా, చేరిన తర్వాత ప్రొబేషన్ ఎంతకాలం?

**Expected relevant chunk IDs**

- `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`
- `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

**Judgments and source passages**

#### offer-c1 — grade 1

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### offer-c2 — grade 1

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### offer-c3 — grade 0

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c4 — grade 0

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 0 | 0 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 2 | 2 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 0 | 0 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 0 | 0 |

**Current expected answer-supporting IDs:** `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

మధ్యలో అధ్యయనం నుంచి తప్పుకుంటే నా అకడమిక్ ఫలితాలకు నష్టం కలుగుతుందా?

**Expected relevant chunk IDs**

- `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

**Judgments and source passages**

#### research-c1 — grade 0

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c2 — grade 2

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### research-c3 — grade 0

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c4 — grade 0

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 0 | 0 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 0 | 0 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 0 | 0 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

- **contextual_correction — research-c1: 0 → 1.** The protocol explicitly says actual water volume is not measured. This supports abstention, not a numerical answer about litres saved.

**Abstention context: contextual Grade 1; metric Grade 0.** No-evidence status remains true. This is not answer-supporting evidence.

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

The protocol explicitly says actual water volume is not measured. This supports abstention, not a numerical answer about litres saved.

Source reference: `{"path": "multilingual-realistic-v1-corpus.md", "start": 6316, "end": 6583}`.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఈ అధ్యయనం పూర్తయ్యాక నిజంగా ఎన్ని లీటర్ల నీరు ఆదా అయింది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### research-c1 — grade 0

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c2 — grade 0

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c3 — grade 0

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c4 — grade 0

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 1 | 1 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 1 | 1 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 0 | 0 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 0 | 0 |

**Current expected answer-supporting IDs:** `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`, `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

గుర్తింపు కీ ఇంకా ఉన్న ట్రాన్స్‌క్రిప్ట్‌ను బయట పరిశోధకుడికి ఇవ్వాలంటే ఏ నిల్వ స్థాయి, ఏ అనుమతులు వర్తిస్తాయి?

**Expected relevant chunk IDs**

- `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`
- `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

**Judgments and source passages**

#### policy-c1 — grade 1

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### policy-c2 — grade 1

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### policy-c3 — grade 0

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c4 — grade 0

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 0 | 0 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 2 | 2 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 0 | 0 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 0 | 0 |

**Current expected answer-supporting IDs:** `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

స్కాలర్‌షిప్ ఇంకా జమ కాలేదు. అన్ని ఫీజులూ వాయిదా వేయవచ్చా?

**Expected relevant chunk IDs**

- `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

**Judgments and source passages**

#### fees-c1 — grade 0

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c2 — grade 2

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### fees-c3 — grade 0

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c4 — grade 0

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 0 | 0 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 0 | 0 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 0 | 0 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

కార్డు ద్వారా చెల్లిస్తే బ్యాంకు ఎంత సర్వీస్ ఛార్జ్ తీసుకుంటుంది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### fees-c1 — grade 0

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c2 — grade 0

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c3 — grade 0

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c4 — grade 0

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 1 | 1 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 1 | 1 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 0 | 0 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 0 | 0 |

**Current expected answer-supporting IDs:** `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`, `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

లెక్చర్ సెలవు రోజున ల్యాబ్ పరీక్ష ఉంది; అనారోగ్యంతో రాలేకపోతే పరీక్ష రద్దయినట్లేనా, లేక సమన్వయకర్తకు ఎప్పటిలో తెలియజేయాలి?

**Expected relevant chunk IDs**

- `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`
- `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

**Judgments and source passages**

#### calendar-c1 — grade 1

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### calendar-c2 — grade 1

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### calendar-c3 — grade 0

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c4 — grade 0

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 0 | 0 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 2 | 2 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 0 | 0 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 0 | 0 |

**Current expected answer-supporting IDs:** `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** semantic_paraphrase
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

లైబ్రరీ బకాయి ఉంటే ప్రస్తుతం చదువుతున్నానని చూపించే సర్టిఫికెట్ కూడా ఆపేస్తారా?

**Expected relevant chunk IDs**

- `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

**Judgments and source passages**

#### circular-c1 — grade 0

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c2 — grade 2

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### circular-c3 — grade 0

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c4 — grade 0

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 0 | 0 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 0 | 0 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 0 | 0 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** no_evidence
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

రిజిస్ట్రార్ వ్యక్తిగత మొబైల్ నంబరు ఏమిటి?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### circular-c1 — grade 0

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c2 — grade 0

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c3 — grade 0

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c4 — grade 0

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 1 | 1 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 1 | 1 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 0 | 0 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 0 | 0 |

**Current expected answer-supporting IDs:** `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`, `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** te (Telugu)
- **Category:** multi_condition
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

నేను ట్రైనీని. LP-07లోని 18 రోజుల సెలవు, ఆరు రోజుల క్యారీ ఫార్వర్డ్ నాకు ఆటోమేటిక్‌గా వర్తిస్తాయా?

**Expected relevant chunk IDs**

- `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`
- `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

**Judgments and source passages**

#### employment-c1 — grade 1

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### employment-c2 — grade 1

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### employment-c3 — grade 0

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c4 — grade 0

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

## Hindi

18 human-reviewed questions. Current decisions precede the preserved original draft records.

### academic-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 0 | 0 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 0 | 0 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 0 | 0 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 2 | 2 |

**Current expected answer-supporting IDs:** `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

वैकल्पिक विषय बदलने की अर्जी कब तक देनी है, और निर्णय कब आएगा?

**Expected relevant chunk IDs**

- `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

**Judgments and source passages**

#### academic-c1 — grade 0

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c2 — grade 0

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c3 — grade 0

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c4 — grade 2

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 2 | 2 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 0 | 0 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 0 | 0 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 0 | 0 |

**Current expected answer-supporting IDs:** `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

- **grade_retained — examinations-c2: 0 → 0.** The earlier English label was a review-note mistake; this decision belongs to the existing Hindi question. The question asks for the normal requirement, not medical condonation.
- **grade_retained — examinations-c2: 0 → 0.** Retain Grade 0: medical condonation exceptions do not answer the question about normal examination eligibility.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

EX-14 के अनुसार सामान्य परीक्षा पात्रता के लिए कितनी उपस्थिति चाहिए?

**Expected relevant chunk IDs**

- `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

**Judgments and source passages**

#### examinations-c1 — grade 2

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### examinations-c2 — grade 0

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c3 — grade 0

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c4 — grade 0

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 0 | 0 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 0 | 0 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 2 | 2 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 0 | 0 |

**Current expected answer-supporting IDs:** `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

नियमित और पूरक परीक्षा के प्रति विषय शुल्क में कितना अंतर है?

**Expected relevant chunk IDs**

- `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

**Judgments and source passages**

#### examinations-c1 — grade 0

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c2 — grade 0

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c3 — grade 2

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### examinations-c4 — grade 0

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 0 | 0 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 0 | 0 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 0 | 0 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 2 | 2 |

**Current expected answer-supporting IDs:** `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

क्या 2 जुलाई को पहली बार छात्रवृत्ति आवेदन कर सकता हूँ, या वह केवल सुधार का समय है?

**Expected relevant chunk IDs**

- `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

**Judgments and source passages**

#### scholarship-c1 — grade 0

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c2 — grade 0

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c3 — grade 0

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c4 — grade 2

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 2 | 2 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 0 | 0 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 0 | 0 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 0 | 0 |

**Current expected answer-supporting IDs:** `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

INT-22 किस वर्ष के छात्रों के लिए है और न्यूनतम CGPA क्या है?

**Expected relevant chunk IDs**

- `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

**Judgments and source passages**

#### internship-c1 — grade 2

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### internship-c2 — grade 0

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c3 — grade 0

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c4 — grade 0

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 0 | 0 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 0 | 0 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 2 | 2 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 0 | 0 |

**Current expected answer-supporting IDs:** `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

क्या मासिक स्टाइपेंड के अलावा यात्रा का पैसा मिलता है?

**Expected relevant chunk IDs**

- `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

**Judgments and source passages**

#### internship-c1 — grade 0

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c2 — grade 0

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c3 — grade 2

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### internship-c4 — grade 0

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 0 | 0 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 0 | 0 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 0 | 0 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 2 | 2 |

**Current expected answer-supporting IDs:** `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

आवेदन की आखिरी तारीख क्या है और आय प्रमाणपत्र कितना पुराना हो सकता है?

**Expected relevant chunk IDs**

- `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

**Judgments and source passages**

#### scheme-c1 — grade 0

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c2 — grade 0

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c3 — grade 0

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c4 — grade 2

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 2 | 2 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 0 | 0 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 0 | 0 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 0 | 0 |

**Current expected answer-supporting IDs:** `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

OF-204 में पद और नियुक्ति से पहले पूरी होने वाली शर्तें क्या हैं?

**Expected relevant chunk IDs**

- `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

**Judgments and source passages**

#### offer-c1 — grade 2

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### offer-c2 — grade 0

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c3 — grade 0

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c4 — grade 0

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 0 | 0 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 0 | 0 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 2 | 2 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 0 | 0 |

**Current expected answer-supporting IDs:** `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

कटौतियों से पहले मासिक कुल वेतन कितना है, और परिवहन भत्ता कितना है?

**Expected relevant chunk IDs**

- `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

**Judgments and source passages**

#### offer-c1 — grade 0

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c2 — grade 0

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c3 — grade 2

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### offer-c4 — grade 0

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 0 | 0 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 0 | 0 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 0 | 0 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 2 | 2 |

**Current expected answer-supporting IDs:** `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

भर्ती और अवलोकन की प्रस्तावित तारीखें क्या हैं?

**Expected relevant chunk IDs**

- `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

**Judgments and source passages**

#### research-c1 — grade 0

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c2 — grade 0

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c3 — grade 0

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c4 — grade 2

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 2 | 2 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 0 | 0 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 0 | 0 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 0 | 0 |

**Current expected answer-supporting IDs:** `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

- **grade_retained — policy-c2: 0 → 0.** Retain Grade 0: external-sharing conditions do not answer the requested distinction between anonymised and pseudonymised transcript access.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

DP-16 में pseudonymised और anonymised transcript की पहुँच के नियम अलग कैसे हैं?

**Expected relevant chunk IDs**

- `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

**Judgments and source passages**

#### policy-c1 — grade 2

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### policy-c2 — grade 0

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c3 — grade 0

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c4 — grade 0

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 0 | 0 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 0 | 0 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 2 | 2 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 0 | 0 |

**Current expected answer-supporting IDs:** `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

परियोजना बंद होने के बाद सहमति पत्र और anonymised transcript कितने वर्ष रखने हैं?

**Expected relevant chunk IDs**

- `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

**Judgments and source passages**

#### policy-c1 — grade 0

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c2 — grade 0

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c3 — grade 2

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### policy-c4 — grade 0

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 0 | 0 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 0 | 0 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 0 | 0 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 2 | 2 |

**Current expected answer-supporting IDs:** `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

बिना विलंब शुल्क भुगतान की आखिरी तारीख क्या है, और देर होने पर कितना शुल्क है?

**Expected relevant chunk IDs**

- `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

**Judgments and source passages**

#### fees-c1 — grade 0

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c2 — grade 0

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c3 — grade 0

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c4 — grade 2

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 2 | 2 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 0 | 0 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 0 | 0 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 0 | 0 |

**Current expected answer-supporting IDs:** `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

CAL-03 के अनुसार पढ़ाई कब शुरू होगी और क्या lecture holiday से assessment भी रद्द हो जाता है?

**Expected relevant chunk IDs**

- `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

**Judgments and source passages**

#### calendar-c1 — grade 2

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### calendar-c2 — grade 0

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c3 — grade 0

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c4 — grade 0

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 0 | 0 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 0 | 0 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 2 | 2 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 0 | 0 |

**Current expected answer-supporting IDs:** `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Project review किस तारीख को और कितने बजे से कितने बजे तक है?

**Expected relevant chunk IDs**

- `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

**Judgments and source passages**

#### calendar-c1 — grade 0

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c2 — grade 0

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c3 — grade 2

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### calendar-c4 — grade 0

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q03

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 0 | 0 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 0 | 0 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 0 | 0 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 2 | 2 |

**Current expected answer-supporting IDs:** `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** numerical_date
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

प्रमाणपत्र काउंटर कब तक आवेदन लेता है और सितंबर में किस दिन बंद रहेगा?

**Expected relevant chunk IDs**

- `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

**Judgments and source passages**

#### circular-c1 — grade 0

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c2 — grade 0

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c3 — grade 0

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c4 — grade 2

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation (verbatim):**

Provides the requested deadline, time window or procedure.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q01

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 2 | 2 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 0 | 0 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 0 | 0 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 0 | 0 |

**Current expected answer-supporting IDs:** `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** reference_keyword
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

LP-07 किन कर्मचारियों पर लागू होता है और वार्षिक छुट्टी कितनी है?

**Expected relevant chunk IDs**

- `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

**Judgments and source passages**

#### employment-c1 — grade 2

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation (verbatim):**

States the referenced rule and the requested scope or requirement.

#### employment-c2 — grade 0

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c3 — grade 0

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c4 — grade 0

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q05

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 0 | 0 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 0 | 0 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 2 | 2 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 0 | 0 |

**Current expected answer-supporting IDs:** `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** hi (Hindi)
- **Category:** table_evidence
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

लगातार तीन दिन बीमार रहने पर कौन-सा प्रमाण चाहिए और साल में कितने sick-leave दिन हैं?

**Expected relevant chunk IDs**

- `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

**Judgments and source passages**

#### employment-c1 — grade 0

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c2 — grade 0

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c3 — grade 2

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation (verbatim):**

The table cells contain the requested amounts, dates or service provisions.

#### employment-c4 — grade 0

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

## Mixed-language

18 human-reviewed questions. Current decisions precede the preserved original draft records.

### academic-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| academic-c1 | `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef` | 1 | 1 |
| academic-c2 | `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1` | 1 | 1 |
| academic-c3 | `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b` | 0 | 0 |
| academic-c4 | `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617` | 0 | 0 |

**Current expected answer-supporting IDs:** `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`, `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Veyara Institute: Academic Regulation AR-27 — `academic`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

AR-27లో audit credits graduationకి count అవుతాయా, failed core courseని electiveతో replace చేయవచ్చా?

**Expected relevant chunk IDs**

- `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`
- `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

**Judgments and source passages**

#### academic-c1 — grade 1

Chunk ID: `7f53a2dbe7f535552536747c2511df8a1b13ea952010d7e7334837058b9d4bef`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [157, 360) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
AR-27 applies to the 2027 four-year B.Tech intake at Veyara Institute. Graduation requires 160 earned credits and a cumulative grade point average of at least 5.00. Audit courses carry no earned credits.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### academic-c2 — grade 1

Chunk ID: `a1ae98b0dfa40c8663a90fa0b71ec266bf7f011a4deb5b50c6a91c8218eca1f1`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [386, 649) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
A student may replace one failed open elective with another approved open elective before semester six. Core courses cannot be replaced. A replacement still requires the programme chair's written approval; it does not erase the failed attempt from the transcript.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### academic-c3 — grade 0

Chunk ID: `cc2068ed7cac87fc57b2e59689887681073ba8ba84a539fe0ceeb2d659ce635b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [675, 810) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Credit classification | Required credits
Core courses | 100
Programme electives | 32
Open electives | 16
Project | 12
Audit courses | 0
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### academic-c4 — grade 0

Chunk ID: `0797c069982b829738fcf857d4cae9b9cef73834b7b34d49578a35ad1440d617`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [836, 1089) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit an elective replacement request through the academic desk by 12 January 2027, 16:00 IST. The chair will publish decisions by 19 January 2027. Late requests move to the next semester; the January decision date is not a second application deadline.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 0 | 0 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 2 | 2 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 0 | 0 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 0 | 0 |

**Current expected answer-supporting IDs:** `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

నా attendance 68% అయితే medical proof ఇచ్చి exam permission పొందవచ్చా, fee pay చేస్తే సరిపోతుందా?

**Expected relevant chunk IDs**

- `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

**Judgments and source passages**

#### examinations-c1 — grade 0

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c2 — grade 2

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### examinations-c3 — grade 0

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c4 — grade 0

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### examinations-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| examinations-c1 | `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8` | 0 | 0 |
| examinations-c2 | `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa` | 0 | 0 |
| examinations-c3 | `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff` | 0 | 0 |
| examinations-c4 | `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Nirava College: Examination Circular EX-14 — `examinations`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Exam hallకి college shuttle ఏ timeకి వస్తుంది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### examinations-c1 — grade 0

Chunk ID: `bf5271f4871a8b39f9fa6b2afaaeb1aa9599818fba4d90314797e90a820a3ca8`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1180, 1401) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
EX-14 covers semester-end examinations at Nirava College. Students normally need 75% attendance in each course and a valid examination registration. Attendance is assessed course by course, not as a semester-wide average.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c2 — grade 0

Chunk ID: `4268ae783ae9f1e5a70efebd6c12645a974f8a3505ca9bfa239fc0e768e3caaa`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1431, 1682) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Students with attendance from 65% to below 75% may request condonation for a documented medical absence. The examination board must approve the request. Attendance below 65% cannot be condoned, and payment of a fee alone does not guarantee permission.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c3 — grade 0

Chunk ID: `95ee7885bfc28612556ed805e1d9546c443897718965d087386f16ad8fdf9bff`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1712, 1877) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Examination service | Fee in INR
Regular course registration | 600
Supplementary course registration | 850
Medical condonation request | 300
Answer-script copy | 150
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### examinations-c4 — grade 0

Chunk ID: `442ace2f1b9a46ebc81e5cb13dbb5e091447472db67ba49c3f9ffc3fc2ddb47a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [1907, 2100) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Regular examination registration closes on 8 March 2027 at 17:00 IST. Medical condonation requests close on 5 March 2027. Supplementary registration uses a separate window ending 15 March 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scholarship-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scholarship-c1 | `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe` | 1 | 1 |
| scholarship-c2 | `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf` | 1 | 1 |
| scholarship-c3 | `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715` | 0 | 0 |
| scholarship-c4 | `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d` | 0 | 0 |

**Current expected answer-supporting IDs:** `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`, `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Sahira Learning Trust: Scholarship SCH-09 — `scholarship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Certified disabilityతో 77% marks, income 230000 ఉంటే SCH-09కి eligibleనా?

**Expected relevant chunk IDs**

- `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`
- `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

**Judgments and source passages**

#### scholarship-c1 — grade 1

Chunk ID: `48b51c00b2353f64f7200462aa0a686dcb4c636c171e2408226251d17845bffe`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2188, 2436) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
SCH-09 is a fictional tuition scholarship for first-year undergraduates at Veyara Institute. Applicants need at least 80% in their qualifying examination and annual household income not exceeding INR 240000. The award does not cover hostel charges.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### scholarship-c2 — grade 1

Chunk ID: `df47eb3179ea3f9845ff850a9b1a7eb1a4af3c79b7887a1962b294c361cdf4cf`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2465, 2741) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
An applicant already receiving another full tuition scholarship is ineligible. A partial book grant is allowed. Students with a certified disability may apply with 75% marks; the income ceiling remains unchanged. Renewal requires a CGPA of 6.50 and no disciplinary suspension.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### scholarship-c3 — grade 0

Chunk ID: `dcdcf46c1f3cb310ddc8f3eed02604778baca2c33dcee93060ad19fbf3c36715`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2770, 2885) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Award component | Annual maximum in INR
Tuition support | 30000
Book allowance | 4000
Hostel support | Not provided
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scholarship-c4 — grade 0

Chunk ID: `3c8aa198fbeee4bc64bfe4c2fea9db40a0392aeaf39fe0c5e2713d995d0f943d`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [2914, 3138) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Upload the marks sheet, income certificate and admission letter by 30 June 2027, 18:00 IST. Corrections to submitted applications are allowed until 3 July 2027; new applications are not accepted during the correction window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 0 | 0 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 2 | 2 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 0 | 0 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 0 | 0 |

**Current expected answer-supporting IDs:** `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఇంటి నుంచే internship చేయవచ్చా, లేక మొత్తం six weeks officeలో ఉండాలా?

**Expected relevant chunk IDs**

- `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

**Judgments and source passages**

#### internship-c1 — grade 0

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c2 — grade 2

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### internship-c3 — grade 0

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c4 — grade 0

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### internship-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| internship-c1 | `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592` | 0 | 0 |
| internship-c2 | `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7` | 0 | 0 |
| internship-c3 | `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3` | 0 | 0 |
| internship-c4 | `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Talora Analytics: Internship Notice INT-22 — `internship`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Internship తర్వాత permanent job salary ఎంత ఉంటుంది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### internship-c1 — grade 0

Chunk ID: `9e59563a6accce0512bdcb53e926e12ce5e1445fb9dc0bd72fe9e1d206418592`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3225, 3486) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
INT-22 invites third-year B.Tech students in computing or electronics to a six-week data operations internship at Talora Analytics. Applicants need a CGPA of at least 7.00 and no active backlogs. The advertised role is data operations, not software development.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c2 — grade 0

Chunk ID: `97b33d363e21e9a8da9b24a37d2a9da365f0a7516933019b11e406cf2cd59fd7`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3514, 3791) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applicants must be available on site for all six weeks. Remote participation is not offered. A laboratory examination may justify up to two approved absence days, but the internship end date will not be extended. A college nomination is required in addition to the online form.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c3 — grade 0

Chunk ID: `03bdd798390c3e029e34a95483bd13457c37e9ffb1dbd9d69fcd94ef47e8dfb3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [3819, 3975) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Item | Provision
Monthly stipend | INR 12000
Travel reimbursement | None
Lunch on working days | Included
Completion certificate | After supervisor approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### internship-c4 — grade 0

Chunk ID: `31e4d1f5fc68e8d5937eb6fbc1066a9eeb18cc2997714ed9ae52c8ecbe76ad27`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4003, 4222) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The online form and college nomination must arrive by 20 April 2027. Interviews run from 27 to 29 April. The internship runs from 10 May to 18 June 2027. Applications submitted after the deadline will not be considered.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### scheme-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| scheme-c1 | `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85` | 1 | 1 |
| scheme-c2 | `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca` | 1 | 1 |
| scheme-c3 | `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9` | 0 | 0 |
| scheme-c4 | `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f` | 0 | 0 |

**Current expected answer-supporting IDs:** `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`, `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Fictional Aroha District: Skill Access Scheme GS-31 — `scheme`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Disability certificate ఉన్న 33-year-old residentకి income 170000 అయితే GS-31 age exception వర్తిస్తుందా?

**Expected relevant chunk IDs**

- `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`
- `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

**Judgments and source passages**

#### scheme-c1 — grade 1

Chunk ID: `97e4254d79ed70bd266a7bdcca15616194b97bf436330507b324badca28f3c85`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4310, 4582) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
GS-31 is a fictional skill-training scheme of the imaginary Aroha District Council. Applicants must be district residents aged 18 to 30 inclusive, with annual household income of at most INR 180000. The scheme pays approved training fees, not an unrestricted cash benefit.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### scheme-c2 — grade 1

Chunk ID: `86cba94ff0e2c008f258902729bde95217d0db20d8e651344b4ba3229be5fbca`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4606, 4852) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Registered apprentices are not eligible while their apprenticeship is active. Applicants with a certified disability may be up to 35 years old; residency and income rules still apply. A previous short workshop does not count as an apprenticeship.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### scheme-c3 — grade 0

Chunk ID: `772eb61ab1393432ae864b0748d8fd927f2e12c706043258ce8a2f366afe2af9`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [4876, 5009) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Training track | Fee support ceiling
Solar equipment maintenance | INR 18000
Office data processing | INR 12000
Tailoring | INR 10000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### scheme-c4 — grade 0

Chunk ID: `f46705a7c61bbac4afb64d85ff3b01cc390ac1560384e5d9f51c77c9f197f06f`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5033, 5248) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Applications open on 1 August 2027 and close on 31 August 2027. Submit residency proof, age proof and an income certificate issued within the previous six months. Selection lists are scheduled for 15 September 2027.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 0 | 0 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 2 | 2 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 0 | 0 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 0 | 0 |

**Current expected answer-supporting IDs:** `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Offer accept చేశాను; ఇంటి నుంచి పని చేయడం automatic rightనా?

**Expected relevant chunk IDs**

- `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

**Judgments and source passages**

#### offer-c1 — grade 0

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c2 — grade 2

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### offer-c3 — grade 0

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c4 — grade 0

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### offer-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| offer-c1 | `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144` | 0 | 0 |
| offer-c2 | `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f` | 0 | 0 |
| offer-c3 | `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b` | 0 | 0 |
| offer-c4 | `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Velora Systems: Fictional Offer OF-204 — `offer`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

ఈ offerలో exact take-home salary after tax ఎంత?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### offer-c1 — grade 0

Chunk ID: `8e44789b5ccdc86ddbb9cf1cf21caf9cf82dc5390a1edcf2b14a9727bbb81144`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5321, 5577) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Offer OF-204 appoints fictional candidate Kiran Veda as a Junior Quality Analyst at Velora Systems. The work location is the imaginary city of Neralis. The offer is conditional on degree completion and satisfactory verification of submitted qualifications.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c2 — grade 0

Chunk ID: `2279d52752ca4fb6ca6a79551fc225a2226dcac76e39f57fee3a58e60a5d312f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5600, 5850) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Probation lasts six months from joining. During probation either party must give 15 calendar days' notice; after confirmation the notice period is 60 calendar days. Remote work requires written manager approval and is not an entitlement in the offer.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c3 — grade 0

Chunk ID: `3dcb263b7af9640baa0a5bc89ef0d7a2f515da0b5e1828c690f375e93b00db4b`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [5873, 5998) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Monthly component | INR
Basic pay | 24000
Housing allowance | 9600
Transport allowance | 2400
Gross before deductions | 36000
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### offer-c4 — grade 0

Chunk ID: `badd091c13afa0f752e8a6fb320e46a425ca9c28afda5c612d5b8b019f393295`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6021, 6231) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Accept the offer by 10 July 2027 and join on 2 August 2027. A request to defer joining must reach HR before 20 July 2027 and requires written approval. Acceptance alone does not approve a deferred joining date.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### research-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| research-c1 | `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd` | 1 | 1 |
| research-c2 | `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4` | 1 | 1 |
| research-c3 | `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd` | 0 | 0 |
| research-c4 | `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5` | 0 | 0 |

**Current expected answer-supporting IDs:** `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`, `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Veyara Research Office: Pilot Protocol RP-08 — `research`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

18+ studentగా consent ఇవ్వగలను, కానీ investigator assessed courseలో ఉన్నాను; RP-08లో volunteer కావచ్చా?

**Expected relevant chunk IDs**

- `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`
- `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

**Judgments and source passages**

#### research-c1 — grade 1

Chunk ID: `3883c370cf3a65ea88ff73a0f4198cade390598c0e3c5662242b070f696714dd`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6316, 6583) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
RP-08 proposes a fictional pilot study comparing two campus water-saving messages. Sixty volunteer students will be randomly assigned to message A or B. The main outcome is self-reported tap-use duration over two weeks; the pilot does not measure actual water volume.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### research-c2 — grade 1

Chunk ID: `74b4f946cea96be0b2eaa8c4c692e98b3b5ac32036852ff03d3959e6cb1acaf4`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6609, 6877) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Participation requires age 18 or above and written consent. Students may withdraw without academic penalty. Volunteers enrolled in the investigator's assessed course are excluded to reduce pressure to participate. Only aggregated findings may appear in public reports.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### research-c3 — grade 0

Chunk ID: `852a217d22514c8d20f8b5dac96327f0c2100512b77c8921377f31c815bb95cd`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [6903, 7026) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Study group | Target volunteers | Observation period
Message A | 30 | 14 days
Message B | 30 | 14 days
Total | 60 | 14 days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### research-c4 — grade 0

Chunk ID: `60667ce7c43213c0a3d02f31943fffb183a983b3e34b97166a2e908fc34fd4c5`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7052, 7288) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Ethics approval must be recorded before recruitment begins on 5 September 2027. Recruitment closes on 12 September; observation starts on 15 September and ends on 28 September 2027. These are proposed dates, not completed study results.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 0 | 0 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 2 | 2 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 0 | 0 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 0 | 0 |

**Current expected answer-supporting IDs:** `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Research public interest కోసం అయితే participant permission లేకుండా బయట share చేయవచ్చా?

**Expected relevant chunk IDs**

- `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

**Judgments and source passages**

#### policy-c1 — grade 0

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c2 — grade 2

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### policy-c3 — grade 0

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c4 — grade 0

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### policy-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| policy-c1 | `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4` | 0 | 0 |
| policy-c2 | `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883` | 0 | 0 |
| policy-c3 | `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7` | 0 | 0 |
| policy-c4 | `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Nirava College: Research Data Policy DP-16 — `policy`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Research vault encryption algorithm పేరు ఏమిటి?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### policy-c1 — grade 0

Chunk ID: `0fcc6ee5c818edf7a7126ace3b4fe50511a6fcdbb6b11b36363de28202ff29a4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7367, 7656) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
DP-16 governs research data held by Nirava College departments. Identifiable interview recordings must be stored in the restricted research vault. Anonymised transcripts may be shared for approved research, but pseudonymised transcripts remain restricted if a re-identification key exists.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c2 — grade 0

Chunk ID: `25c7f97566f80faf9cd46c1215fe1eb657939ec4e9c7fb14f6943bb9fd276883`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7680, 7944) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
External sharing requires participant consent that covers the proposed use and approval from the data steward. Public-interest purpose alone does not remove these requirements. Legally mandated retention suspends ordinary deletion until the legal hold is released.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c3 — grade 0

Chunk ID: `008af888bae9a4ad7a6d08172ebba0b9d34b23865267bf5eda0b97a0bb5c18d7`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [7968, 8152) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Record class | Standard retention
Identifiable audio | 12 months after transcription
Anonymised transcript | 5 years after project closure
Consent forms | 7 years after project closure
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### policy-c4 — grade 0

Chunk ID: `aff0ff63876313ee2b65b641c4e6d8a2d091c22983bb5c9cf2d081cd99cb23ba`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8176, 8417) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Departments must submit their first data inventory by 15 October 2027. The steward reviews access permissions every six months. A suspected data exposure must be reported within 24 hours of discovery, even if the full scope is not yet known.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### fees-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| fees-c1 | `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249` | 1 | 1 |
| fees-c2 | `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f` | 1 | 1 |
| fees-c3 | `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab` | 0 | 0 |
| fees-c4 | `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a` | 0 | 0 |

**Current expected answer-supporting IDs:** `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`, `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Veyara Accounts Office: Fee Schedule FS-12 — `fees`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Caution deposit refundable కాబట్టి చదువుతున్నప్పుడే దాన్ని tuition duesకి adjust చేయవచ్చా?

**Expected relevant chunk IDs**

- `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`
- `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

**Judgments and source passages**

#### fees-c1 — grade 1

Chunk ID: `251a0a36a8ac58a83394c4b50bb496ce5c02de45e2927ba0d738e7bf3ad2d249`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8492, 8733) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
FS-12 applies to semester-one fees for the 2027 B.Tech intake. Tuition and laboratory fees are recurring semester charges. The caution deposit is paid once on admission and is refundable after clearance of dues; it is not a tuition discount.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### fees-c2 — grade 1

Chunk ID: `b4dbdaf3e3145033a48af013c54cf85a1b1b7fac786dea9c81975ca8b949064f`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [8755, 9024) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Approved scholarship recipients may defer only the tuition portion until the scholarship is credited. Laboratory and registration fees remain due on the normal date. The refundable caution deposit cannot be used to pay outstanding tuition while the student is enrolled.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### fees-c3 — grade 0

Chunk ID: `f5f41c829012587515dddbc6861ca0112aab16bdf9a77543a4e59c44a22164ab`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9046, 9181) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Charge | INR
Tuition | 42000
Laboratory | 6000
Registration | 1500
Refundable caution deposit | 5000
Total payable on admission | 54500
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### fees-c4 — grade 0

Chunk ID: `41b44f1a4219b141d0381e48641ef86f5c3372e6a0022391edf4076041fe3f7a`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9203, 9423) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Pay semester-one fees by 25 July 2027. A flat late fee of INR 500 applies from 26 July through 2 August. Payments after 2 August require accounts-office approval; paying the late fee does not extend this approval window.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 0 | 0 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 2 | 2 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 0 | 0 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 0 | 0 |

**Current expected answer-supporting IDs:** `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Personal trip వల్ల lab test miss అయితే make-up assessment దొరుకుతుందా?

**Expected relevant chunk IDs**

- `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

**Judgments and source passages**

#### calendar-c1 — grade 0

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c2 — grade 2

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### calendar-c3 — grade 0

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c4 — grade 0

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### calendar-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| calendar-c1 | `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4` | 0 | 0 |
| calendar-c2 | `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9` | 0 | 0 |
| calendar-c3 | `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3` | 0 | 0 |
| calendar-c4 | `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Nirava Academic Office: Calendar CAL-03 — `calendar`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Mid-semester test ఏ room numberలో జరుగుతుంది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### calendar-c1 — grade 0

Chunk ID: `c68665f2a96560a347336095375766a18d719ba6ae60a054e18373fc755678f4`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9503, 9733) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
CAL-03 is the provisional autumn 2027 calendar for Nirava College. Teaching starts on 4 August 2027. Laboratory groups follow their assigned slots; a lecture holiday does not automatically cancel a separately scheduled assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c2 — grade 0

Chunk ID: `4a3ae41a4598ddff806636ce037d6fc2fe8e8020b35f4646e461b00f7a7526d9`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [9759, 10011) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
A missed laboratory assessment may be rescheduled only for certified illness or an approved institutional event. The student must notify the course coordinator within two working days. Personal travel is not an approved reason for a make-up assessment.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c3 — grade 0

Chunk ID: `c9a28f1e4b1fb774916b0ea5433b7d1982f32887792fa8e0055a14d43ef418a3`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10037, 10255) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Event | Date | Time
Orientation | 2 August 2027 | 09:00-12:00
Mid-semester test | 20 September 2027 | 10:00-12:00
Project review | 18 October 2027 | 14:00-17:00
Semester-end examination | 22 November 2027 | 09:00-12:00
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### calendar-c4 — grade 0

Chunk ID: `c1135b0603f738f583c727e5b4be976607cf0f6b829c4f892dbd3fd3443acf31`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10281, 10535) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Course registration closes on 8 August 2027. Timetable clashes must be reported by 10 August. Requests to change laboratory groups close on 12 August, subject to available capacity. A group-change request does not excuse attendance in the original group.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### circular-q04

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| circular-c1 | `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664` | 1 | 1 |
| circular-c2 | `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92` | 1 | 1 |
| circular-c3 | `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5` | 0 | 0 |
| circular-c4 | `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3` | 0 | 0 |

**Current expected answer-supporting IDs:** `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`, `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** multi_condition
- **Expected document:** Veyara Registrar: Certificate Circular ADM-41 — `circular`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Course-completion letter final degreeతో sameనా, library dues pending ఉంటే collect చేయవచ్చా?

**Expected relevant chunk IDs**

- `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`
- `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

**Judgments and source passages**

#### circular-c1 — grade 1

Chunk ID: `6a56bc3a86607ed83bba375bed6419d02741b91b0cf54d40396dc0be9e70b664`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10621, 10879) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
ADM-41 distinguishes three documents issued by the Veyara registrar. A bonafide certificate confirms current enrolment; a transcript lists grades; a course-completion letter confirms that academic requirements are met but is not the final degree certificate.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### circular-c2 — grade 1

Chunk ID: `255e5a98de5052d55d84010e2304729578f92656712e85fbb62d25d2e2368b92`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [10905, 11206) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Students with unpaid library dues may obtain a bonafide certificate but cannot collect a course-completion letter until clearance is recorded. A transcript may be sent directly to another institution on written authorisation. A friend cannot collect it without signed authorisation and identification.
```

**Assigned explanation (verbatim):**

Provides one necessary part of the combined scope-and-exception answer; the other passage is also required.

#### circular-c3 — grade 0

Chunk ID: `44818ac69a3225494c0d24b3979a63d5a7c0ca531159c0cab9c89479a20addf5`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11232, 11407) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Service | Fee | Normal processing
Bonafide certificate | INR 100 | 2 working days
Transcript set | INR 500 | 7 working days
Course-completion letter | INR 200 | 3 working days
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### circular-c4 — grade 0

Chunk ID: `06f86124d657bc159e0f48d5420fc296f4987e37c27aa12fa99471457d96c3c3`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11433, 11642) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
The certificate counter accepts applications from 10:00 to 15:00 on working days. It will be closed on 9 September 2027 for record maintenance. Requests received after 15:00 are logged on the next working day.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q02

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 0 | 0 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 2 | 2 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 0 | 0 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 0 | 0 |

**Current expected answer-supporting IDs:** `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** terminology_mismatch
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Holiday workకి వచ్చిన comp-offని annual leaveలా next yearకి carry చేయవచ్చా?

**Expected relevant chunk IDs**

- `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

**Judgments and source passages**

#### employment-c1 — grade 0

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c2 — grade 2

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Exact supporting evidence (verbatim):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation (verbatim):**

States the exception or permission needed to answer the paraphrased question.

#### employment-c3 — grade 0

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c4 — grade 0

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---

### employment-q06

**Current review status:** `human_reviewed` (not approved)

**Reviewer:** not supplied. **Review date:** not supplied.

**Current answer-support judgments**

| Chunk label | Stable chunk ID | Original grade | Current metric grade |
|---|---|---:|---:|
| employment-c1 | `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96` | 0 | 0 |
| employment-c2 | `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40` | 0 | 0 |
| employment-c3 | `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153` | 0 | 0 |
| employment-c4 | `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268` | 0 | 0 |

**Current expected answer-supporting IDs:** None; no supporting answer evidence.

No grade corrections or separate discussion decisions were supplied for this question.

**Preserved original draft record (historical grades and explanations)**


- **Language:** mixed (Mixed-language)
- **Category:** no_evidence
- **Expected document:** Talora People Office: Leave Policy LP-07 — `employment`
- **Review status (original):** `draft_unreviewed`

**Original question (verbatim)**

Unused leave encashmentలో ఒక్క రోజుకి ఎంత డబ్బు వస్తుంది?

**Expected relevant chunk IDs**

None. The dataset explicitly marks this question as having no relevant evidence.

**No-evidence reason (verbatim)**

The selected document does not state the requested fact; no answer should be inferred from another document or general knowledge.

**Judgments and source passages**

#### employment-c1 — grade 0

Chunk ID: `62c87d2b970907810fb44b95c9b72e3688ea35891dfa0fcf7e116e291d656e96`

Source: `paragraph`, index 1; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [11727, 11992) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
LP-07 applies to confirmed employees of Talora Analytics. Annual leave is 18 working days per calendar year, credited monthly. Trainees follow their training agreement instead. Unused annual leave is distinct from compensatory time earned for approved holiday work.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c2 — grade 0

Chunk ID: `3ac8da472d6e85b25f198f9ccd617754f5a952ef1874f50bd14a753aaa3cdd40`

Source: `paragraph`, index 2; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12020, 12283) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Up to six unused annual-leave days may be carried into the next year and must be used by 31 March. Compensatory time expires 60 days after it is earned and cannot be carried under the annual-leave rule. Managers must approve leave before travel bookings are made.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c3 — grade 0

Chunk ID: `f709654fc2ffb1561dd8f0ad83def7e86ca892cf3dbe440c33dc8df7f68a6153`

Source: `table`, index 3; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12311, 12518) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Leave type | Annual entitlement | Evidence
Annual leave | 18 working days | Prior approval
Sick leave | 8 working days | Medical note after 2 consecutive days
Personal leave | 4 working days | Prior approval
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

#### employment-c4 — grade 0

Chunk ID: `9d59137e6fd890cdab95a0cc70c59baba3fee45aa98a86c7acd4a55e1f6c3268`

Source: `paragraph`, index 4; page: not supplied.
Source span: `multilingual-realistic-v1-corpus.md` characters [12546, 12801) (Unicode character offsets).

**Candidate passage for reviewer inspection (not labelled supporting evidence):**

```text
Submit requests for three or more consecutive annual-leave days at least seven calendar days before the first day off. Emergency sick leave must be reported by 10:00 on the first day of absence. HR publishes carry-forward balances on 10 January each year.
```

**Assigned explanation:** No per-chunk explanation is supplied in the dataset for this grade-0 judgment. The reviewer should assess it against the question and the full document.

**Review checklist for this question**

- [ ] Grammar and natural wording checked.
- [ ] Translation/meaning checked.
- [ ] Clarity and ambiguity checked.
- [ ] Evidence answers the question.
- [ ] Missing relevant chunks checked.
- [ ] No-evidence claim checked, if applicable.
- [ ] Grades checked.

**Reviewer corrections and comments — leave blank until review**

- Reviewer: ________________________________________
- Review date: _____________________________________
- Proposed disposition (approve / revise / reject): ____________________
- Corrected question wording: ________________________________________
  ___________________________________________________________________
- Proposed document or chunk-ID corrections: _________________________
  ___________________________________________________________________
- Proposed grades (chunk ID → grade; original grades above remain unchanged):
  ___________________________________________________________________
- Missing evidence / corrected quotations and source references: _______
  ___________________________________________________________________
- Explanation for proposed changes: __________________________________
  ___________________________________________________________________
- Reviewer comments / unresolved concerns: ___________________________
  ___________________________________________________________________

---
