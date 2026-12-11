import json
from pathlib import Path

base_dir = Path(r"C:\projects\DocumindAI\backend\evaluation\datasets\multilingual-native-v1")
corpus_path = base_dir / "corpus.json"
out_path = base_dir / "hindi-offline-review.md"

with open(corpus_path, "r", encoding="utf-8") as f:
    c = json.load(f)

hindi_docs = [d for d in c["documents"] if d["language"] == "hi"]
hindi_doc_ids = {d["id"] for d in hindi_docs}
hindi_queries = [q for q in c["queries"] if q["document_id"] in hindi_doc_ids]

chunks_by_id = {
    ch["id"]: (doc["id"], ch["ordinal"], ch["text"], ch["source_ref"])
    for doc in hindi_docs
    for ch in doc["chunks"]
}

lines = [
    "# Offline Human Review Workbook: Hindi Benchmark Subset",
    "",
    "> **Status:** Standalone offline review workbook for the 24 Hindi-targeted questions in `multilingual-native-v1`.",
    "> **Local-Only Processing Notice:** Hindi document content is gated under `external_embedding_processing: null`. All review, verification, and inspection in this workbook is performed strictly offline without cloud LLM completion or external embedding API transmission.",
    "",
    "- **Target Documents:** 2 (`hi-water-security`, `hi-metrology`)",
    "- **Total Chunks:** 18 production-aligned chunks (8 for Water Security, 10 for Metrology)",
    "- **Total Questions:** 24 (20 answerable, 4 unanswerable)",
    "- **Review State:** `draft_unreviewed` (All 24 queries pending human review)",
    "",
    "---",
    "",
    "## 1. Hindi Chunk Reference Inventory",
    "",
]

for doc in hindi_docs:
    lines.append(f"### Document: `{doc['id']}` ({len(doc['chunks'])} chunks)")
    lines.append(f"- **Rights Notice:** `external_embedding_processing = {doc['rights']['allowed_uses']['external_embedding_processing']}`")
    lines.append("")
    for ch in doc["chunks"]:
        lines.append(f"#### Chunk `{ch['id'][:16]}...` (Ordinal {ch['ordinal']})")
        lines.append(f"- **Source Ref:** `{ch['source_ref']['path']}` [{ch['source_ref']['start']}:{ch['source_ref']['end']}]")
        lines.append(f"- **Character Count:** {len(ch['text'])}")
        lines.append("```text")
        lines.append(ch["text"])
        lines.append("```")
        lines.append("")

lines.extend([
    "---",
    "",
    "## 2. Hindi Query Adjudication Sheets",
    "",
])

current_doc = None
for q in hindi_queries:
    doc_id = q["document_id"]
    if doc_id != current_doc:
        current_doc = doc_id
        doc_q_count = len([x for x in hindi_queries if x["document_id"] == doc_id])
        lines.append(f"### Adjudication: `{doc_id}` ({doc_q_count} Questions)")
        lines.append("")

    lines.append(f"#### Query `{q['id']}` [{q['category']}]")
    lines.append(f"- **Question:** {q['text']}")
    lines.append(f"- **Language:** `{q['language']}` | **Category:** `{q['category']}` | **Target Document:** `{doc_id}`")
    lines.append(f"- **Expected Relevant Chunk IDs:** {q['expected_relevant_chunk_ids']}")
    no_ev_str = f" (Reason: {q['no_evidence_reason']})" if q["no_evidence"] else ""
    lines.append(f"- **No Evidence:** `{q['no_evidence']}`{no_ev_str}")
    lines.append("")

    if q["evidence"]:
        lines.append("**Evidence Quotes:**")
        for ev in q["evidence"]:
            cid = ev["chunk_id"]
            doc_id_c, ord_c, _, _ = chunks_by_id[cid]
            grade = q["relevance"].get(cid, 0)
            lines.append(f"- Chunk `{cid[:16]}...` (Ordinal {ord_c}, Grade {grade}):")
            lines.append(f"  > \"{ev['quote']}\"")
            lines.append(f"  - *Explanation:* {ev['explanation']}")
        lines.append("")

    lines.append("**Chunk Relevance Judgments:**")
    lines.append("| Chunk ID | Ordinal | Relevance Grade | Assessment |")
    lines.append("|---|:---:|:---:|---|")
    doc_chunks = [ch for d in hindi_docs if d["id"] == doc_id for ch in d["chunks"]]
    for ch in doc_chunks:
        cid = ch["id"]
        grade = q["relevance"].get(cid, 0)
        assessment = "Irrelevant (Grade 0)"
        if grade == 2:
            assessment = "**Highly Relevant (Grade 2)** — Direct answer"
        elif grade == 1:
            assessment = "*Partially Relevant (Grade 1)* — Supporting context"
        lines.append(f"| `{cid[:16]}...` | {ch['ordinal']} | {grade} | {assessment} |")

    lines.append("")
    lines.append("---")
    lines.append("")

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"Generated {out_path.name} with {len(lines)} lines.")
