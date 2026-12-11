"""Read-only corpus-stage checks with production-aligned chunk validation.

No questions, retrieval, network or database.
"""

import hashlib
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path
from statistics import mean, median
from uuid import NAMESPACE_URL, uuid5


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.parts.append("\n")


def extract(raw):
    html = raw.decode("utf-8")
    marker = '<div class="article" id="article_body">'
    start = html.index(marker) + len(marker)
    end = html.index("</div>", start)
    body = html[start:end]
    assert "<div" not in body and "<img" not in body and "<blockquote" not in body
    blocks = []
    for match in re.finditer(r"<(p|li)\b[^>]*>(.*?)</\1>", body, re.S):
        parser = Text()
        parser.feed(match[2])
        text = "".join(parser.parts).replace("\r\n", "\n").replace("\r", "\n").strip()
        if text:
            blocks.append(
                {
                    "text": text,
                    "html_start": start + match.start(),
                    "html_end": start + match.end(),
                    "html_tag": match[1],
                }
            )
    assert blocks[0]["text"] == "వ్యాససంగ్రహం:"
    assert blocks[-1]["text"].startswith("Language Technical Resources for Telugu (2025)")
    return blocks


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


@dataclass
class CorpusSegment:
    id: object
    document_id: object
    ordinal: int
    text: str
    source_kind: str
    source_index: int
    page_number: object


def audit(doc):
    chunks = doc["chunks"]
    lengths = [len(c["text"]) for c in chunks]
    duplicates = [
        [c["ordinal"] for c in chunks if c["text"] == value]
        for value, count in Counter(c["text"] for c in chunks).items()
        if count > 1
    ]
    near = []
    for i, left in enumerate(chunks):
        for right in chunks[i + 1 :]:
            a, b = left["text"], right["text"]
            if a == b or min(len(a), len(b)) / max(len(a), len(b)) < 0.9:
                continue
            if SequenceMatcher(None, a, b, autojunk=False).ratio() >= 0.9:
                near.append([left["ordinal"], right["ordinal"]])
    spans = [c["source_ref"] for c in chunks]
    return {
        "corpus_characters": doc["corpus"]["document_end"],
        "chunks": len(chunks),
        "min_characters": min(lengths),
        "max_characters": max(lengths),
        "mean_characters": mean(lengths),
        "median_characters": median(lengths),
        "under_100_characters": sum(n < 100 for n in lengths),
        "under_200_characters": sum(n < 200 for n in lengths),
        "overlapping_span_pairs": sum(
            b["start"] < a["end"] for a, b in zip(spans, spans[1:], strict=False)
        ),
        "adjacent_gaps": sorted(
            {b["start"] - a["end"] for a, b in zip(spans, spans[1:], strict=False)}
        ),
        "exact_duplicate_ordinal_groups": duplicates,
        "near_duplicate_ordinal_pairs": near,
        "near_duplicate_rule": "SequenceMatcher(autojunk=False) >= 0.90; exact matches separate",
    }


def verify(folder):
    backend = folder.parents[2]
    sys.path.insert(0, str(backend))
    from extract_sources import extract as extract_added

    from app.modules.rag.chunking import ChunkingConfig, chunk_document_segments
    from evaluation.schema_v2 import validate_document
    from evaluation.validate_benchmark import validate

    path = folder / "corpus.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["schema_version"] == 2 and len(data["queries"]) == 48
    assert data["stage"] == "draft_benchmark"
    assert len(data["documents"]) == 4
    assert Counter(d["language"] for d in data["documents"]) == {"te": 2, "hi": 2}
    all_ids = set()
    for doc in data["documents"]:
        validate_document(path, doc)
        raw = (folder / doc["source_artifact"]["local_file"]).read_bytes()
        blocks = (
            extract(raw) if doc["id"] == "te-language-resources" else extract_added(raw, doc["id"])
        )
        corpus = "\n\n".join(block["text"] for block in blocks) + "\n"
        assert (folder / doc["corpus"]["path"]).read_bytes() == corpus.encode("utf-8")
        assert "\ufffd" not in corpus and "\x00" not in corpus
        assert not re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", corpus)
        assert not re.search(r"(?:\+91[\s-]*)?\b[6-9]\d{9}\b", corpus)

        # Verify production chunking reproduces the doc chunks deterministically
        doc_uuid = uuid5(NAMESPACE_URL, doc["id"])
        segments = [
            CorpusSegment(
                id=uuid5(doc_uuid, f"seg_{i}"),
                document_id=doc_uuid,
                ordinal=i,
                text=b["text"],
                source_kind="table"
                if b.get("html_tag") == "tr" or b.get("source_kind") in ("table", "table_row")
                else "paragraph",
                source_index=i + 1,
                page_number=None,
            )
            for i, b in enumerate(blocks)
        ]
        prod_chunks = chunk_document_segments(segments, ChunkingConfig())
        assert len(prod_chunks) == len(doc["chunks"])

        mappings = json.loads(
            (folder / doc["extraction"].get("source_map", "source-map.json")).read_text(
                encoding="utf-8"
            )
        )
        assert len(mappings) == len(doc["chunks"])

        for ordinal, (pc, chunk, mapping) in enumerate(
            zip(prod_chunks, doc["chunks"], mappings, strict=True)
        ):
            assert chunk["ordinal"] == ordinal
            assert chunk["source_kind"] == pc.source_kind
            assert chunk["source_kind"] in ("paragraph", "table")
            assert chunk["source_index"] == ordinal + 1 and chunk["page_number"] is None
            assert chunk["text"] == pc.text
            start = chunk["source_ref"]["start"]
            end = chunk["source_ref"]["end"]
            assert corpus[start:end] == chunk["text"]
            assert chunk["source_ref"] == dict(path=doc["corpus"]["path"], start=start, end=end)
            key = sha(f"{data['version']}\n{doc['id']}\n{ordinal}\n{chunk['text']}".encode())
            assert chunk["id"] == key and key not in all_ids
            assert mapping["chunk_id"] == key
            assert mapping["ordinal"] == ordinal
            assert mapping["corpus_start"] == start
            assert mapping["corpus_end"] == end
            assert mapping["text"] == chunk["text"]
            assert bool(mapping["source_blocks"])
            all_ids.add(key)

        assert doc["language"] == doc["original_language"]
        low, high = ("\u0c00", "\u0c7f") if doc["language"] == "te" else ("\u0900", "\u097f")
        assert sum(low <= c <= high for c in corpus) > 1000

    record = json.loads((folder / "acquisition-record.json").read_text(encoding="utf-8"))
    for name, digest in {**record["preserved_files"], **record["new_source_hashes"]}.items():
        assert sha((folder / name).read_bytes()) == digest, name
    for doc in data["documents"][2:]:
        evidence = (folder / doc["language_verification"]["local_evidence"]).read_text(
            encoding="utf-8"
        )
        assert "Original speech was delivered in Hindi" in evidence
        assert doc["rights"]["allowed_uses"]["external_embedding_processing"] is None
    assert "no need for any prior approval" in (folder / "pib-reuse-policy.source.html").read_text(
        encoding="utf-8"
    )
    expected = json.loads((folder / "protected-v1-sha256.json").read_text(encoding="utf-8"))
    for name, digest in expected.items():
        assert sha((backend / name).read_bytes()) == digest, name
    benchmark_validation = validate(path)
    return {
        "corpus_only_validation": "PASS",
        "full_benchmark_validation": "PASS",
        "benchmark_validation_summary": benchmark_validation,
        "documents": len(data["documents"]),
        "chunks": len(all_ids),
        "questions": len(data["queries"]),
        "languages": dict(Counter(d["language"] for d in data["documents"])),
        "chunks_by_language": {
            lang: sum(len(d["chunks"]) for d in data["documents"] if d["language"] == lang)
            for lang in ("te", "hi")
        },
        "query_distribution": {
            "by_language": dict(Counter(q["language"] for q in data["queries"])),
            "by_category": dict(Counter(q["category"] for q in data["queries"])),
            "by_document": dict(Counter(q["document_id"] for q in data["queries"])),
            "by_answerability": dict(
                Counter(
                    "unanswerable" if q["no_evidence"] else "answerable" for q in data["queries"]
                )
            ),
            "by_review_status": dict(Counter(q["review"]["status"] for q in data["queries"])),
        },
        "preserved_existing_document": (
            "PASS: source files verified; production-aligned chunking applied"
        ),
        "chunk_quality": {d["id"]: audit(d) for d in data["documents"]},
        "protected_v1_hashes_matching": len(expected),
        "source_hashes": {
            d["source_artifact"]["local_file"]: d["source_artifact"]["sha256"]
            for d in data["documents"]
        },
        "checks": [
            "v2 document metadata",
            "source SHA-256",
            "UTF-8 and Unicode offsets",
            "deterministic chunk IDs",
            "production-aligned chunking validation",
            "complete article-body extraction",
            "source-to-corpus mapping",
            "contact-pattern exclusion",
            "no placeholder questions",
            "protected asset SHA-256",
        ],
        "limitations": [
            "Language origin and rights are source-evidence assessments, not human approval.",
            "Hindi external processing is unresolved (null); Gemini gate rejects it.",
            "Automated contact scan is not a general personal-data detector.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).resolve().parent), ensure_ascii=False, indent=2))
