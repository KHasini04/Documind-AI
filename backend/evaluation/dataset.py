"""Shared dataset loading and structural validation; no retrieval side effects."""

import json
import re
from pathlib import Path

from evaluation.metrics import metrics


def load_dataset(path):
    return validate_structure(json.loads(Path(path).read_text(encoding="utf-8")))


def validate_structure(data):
    if not data.get("version") or not data.get("label_status") or not data.get("pipeline_version"):
        raise ValueError("Dataset version, label status and pipeline required")
    schema = data.get("schema_version")
    if schema is not None and (type(schema) is not int or schema not in {1, 2}):
        raise ValueError("Unsupported schema version")
    documents, chunks, queries = {}, set(), set()
    for doc in data["documents"]:
        if doc["id"] in documents:
            raise ValueError("Duplicate document ID")
        documents[doc["id"]] = set()
        for chunk in doc["chunks"]:
            key = chunk["id"]
            if not re.fullmatch(r"[0-9a-f]{64}", key) or key in chunks or not chunk["text"].strip():
                raise ValueError("Invalid or duplicate chunk")
            if type(chunk["source_index"]) is not int or chunk["source_index"] < 1:
                raise ValueError("Invalid source index")
            page = chunk["page_number"]
            if page is not None and (type(page) is not int or page < 1):
                raise ValueError("Invalid page number")
            chunks.add(key)
            documents[doc["id"]].add(key)
    for query in data["queries"]:
        if query["id"] in queries or not query["text"].strip():
            raise ValueError("Invalid query ID/text")
        queries.add(query["id"])
        if not query["language"] or not query["category"]:
            raise ValueError("Query groups required")
        if (
            query["document_id"] not in documents
            or not set(query["relevance"]) <= documents[query["document_id"]]
        ):
            raise ValueError("Relevance labels must reference chunks in the query document")
        metrics([], query["relevance"], 1)
    if not queries:
        raise ValueError("Dataset must contain queries")
    return data
