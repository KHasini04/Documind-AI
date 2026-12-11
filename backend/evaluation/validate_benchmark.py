"""Validate authored benchmark references without embedding or retrieving."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from evaluation.dataset import load_dataset, validate_structure
from evaluation.review import DATASET_STATUSES, validate_review
from evaluation.schema_v2 import validate_document, validate_query

LANGUAGES = {"en", "te", "hi", "mixed"}
CATEGORIES = {
    "reference_keyword",
    "semantic_paraphrase",
    "terminology_mismatch",
    "numerical_date",
    "multi_condition",
    "table_evidence",
    "no_evidence",
}
STATUSES = DATASET_STATUSES
DEFAULT = Path(__file__).parent / "datasets" / "multilingual-realistic-v1.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(path=DEFAULT, *, data=None):
    path = Path(path)
    data = load_dataset(path) if data is None else validate_structure(data)
    require(
        type(data.get("schema_version")) is int and data["schema_version"] in {1, 2},
        "Unsupported schema version",
    )
    require(data["label_status"] in STATUSES, "Invalid dataset review status")
    require(
        data.get("grade_scale")
        == {"0": "irrelevant", "1": "partially relevant", "2": "highly relevant"},
        "Invalid grade scale",
    )
    chunks, documents, corpus_cache = {}, {}, {}
    for doc in data["documents"]:
        if data["schema_version"] == 1:
            require(
                doc.get("synthetic") is True and bool(doc.get("title")),
                "Synthetic document/title required",
            )
        else:
            validate_document(path, doc)
        documents[doc["id"]] = doc
        for ordinal, chunk in enumerate(doc["chunks"]):
            require(chunk.get("ordinal") == ordinal, "Noncanonical chunk ordinal")
            require(chunk["source_kind"] in {"paragraph", "table"}, "Invalid source kind")
            ref = chunk["source_ref"]
            source = (path.parent / ref["path"]).resolve()
            require(source.parent == path.parent.resolve(), "Source must be in dataset directory")
            if source not in corpus_cache:
                corpus_cache[source] = source.read_text(encoding="utf-8")
            text = corpus_cache[source]
            require(
                type(ref["start"]) is int
                and type(ref["end"]) is int
                and 0 <= ref["start"] < ref["end"] <= len(text),
                "Invalid source offsets",
            )
            require(text[ref["start"] : ref["end"]] == chunk["text"], "Source text mismatch")
            expected = hashlib.sha256(
                f"{data['version']}\n{doc['id']}\n{ordinal}\n{chunk['text']}".encode()
            ).hexdigest()
            require(expected == chunk["id"], "Chunk ID does not match source content")
            chunks[chunk["id"]] = chunk
    seen_text = set()
    for query in data["queries"]:
        require(query["language"] in LANGUAGES, "Invalid language label")
        require(query["category"] in CATEGORIES, "Invalid category label")
        require(query["text"] not in seen_text, "Duplicate question text")
        seen_text.add(query["text"])
        require(
            all(type(g) is int and g in (0, 1, 2) for g in query["relevance"].values()),
            "Invalid relevance grade",
        )
        positive = {key for key, grade in query["relevance"].items() if grade > 0}
        expected = query["expected_relevant_chunk_ids"]
        require(
            len(expected) == len(set(expected)) and set(expected) == positive,
            "Positive IDs mismatch",
        )
        require(type(query["no_evidence"]) is bool, "No-evidence flag must be boolean")
        require(
            query["no_evidence"] == (query["category"] == "no_evidence"),
            "No-evidence category mismatch",
        )
        require(query["no_evidence"] == (not positive), "No-evidence positive judgments conflict")
        if query["no_evidence"]:
            require(bool(query.get("no_evidence_reason")), "No-evidence reason required")
        evidence_ids = set()
        for evidence in query["evidence"]:
            key = evidence["chunk_id"]
            require(
                key in positive and key not in evidence_ids,
                "Evidence must uniquely reference a positive chunk",
            )
            evidence_ids.add(key)
            require(
                bool(evidence["quote"]) and evidence["quote"] in chunks[key]["text"],
                "Unsupported evidence quote",
            )
            require(evidence["source_ref"] == chunks[key]["source_ref"], "Evidence source mismatch")
            require(bool(evidence["explanation"].strip()), "Evidence explanation missing")
        require(evidence_ids == positive, "Every positive judgment requires evidence")
        if data["schema_version"] == 2:
            validate_query(query, documents[query["document_id"]])
        review = query.get("review")
        validate_review(review)
        contextual_ids = set()
        for context in review.get("contextual_judgments", []):
            key = context["chunk_id"]
            require(
                query["no_evidence"] and key in query["relevance"] and key not in contextual_ids,
                "Abstention context must uniquely reference an unanswerable query's chunk",
            )
            contextual_ids.add(key)
            require(
                context["judgment_kind"] == "abstention_context"
                and type(context["contextual_grade"]) is int
                and context["contextual_grade"] in (1, 2)
                and context["metric_grade"] == query["relevance"][key] == 0,
                "Contextual judgments cannot supply metric relevance",
            )
            require(
                bool(context["quote"])
                and context["quote"] in chunks[key]["text"]
                and context["source_ref"] == chunks[key]["source_ref"]
                and bool(context["explanation"].strip()),
                "Invalid abstention-context evidence",
            )
        # mixed_review is explicitly a working dataset, not an approval claim.
        if data["label_status"] != "mixed_review":
            require(
                review["status"] == data["label_status"],
                "Dataset review label conflicts with query status; use mixed_review",
            )
    return dict(
        version=data["version"],
        documents=len(documents),
        chunks=len(chunks),
        queries=len(data["queries"]),
        document_languages=dict(Counter(d["language"] for d in data["documents"])),
        languages=dict(Counter(q["language"] for q in data["queries"])),
        categories=dict(Counter(q["category"] for q in data["queries"])),
        review_status=dict(Counter(q["review"]["status"] for q in data["queries"])),
        positive_judgments=sum(g > 0 for q in data["queries"] for g in q["relevance"].values()),
        no_evidence=sum(q["no_evidence"] for q in data["queries"]),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", nargs="?", type=Path, default=DEFAULT)
    print(json.dumps(validate(parser.parse_args().dataset), ensure_ascii=False, indent=2))
