"""Version-2 source admission checks; never fetch sources or infer permissions."""

import hashlib
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

LANGUAGES = {"en", "te", "hi", "mixed"}
COMPONENT_LANGUAGES = LANGUAGES - {"mixed"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    require(nonblank(value), "Source timestamp required")
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        raise ValueError("Invalid source timestamp") from None
    require(parsed.tzinfo is not None and parsed.utcoffset() is not None, "Timezone required")


def url(value):
    require(nonblank(value), "Source URL required")
    try:
        parsed = urlsplit(value)
        valid = (
            parsed.scheme in {"https", "http"}
            and bool(parsed.hostname)
            and parsed.username is None
            and parsed.password is None
        )
    except ValueError:
        valid = False
    require(valid, "Invalid source URL")


def verified(record):
    require(isinstance(record, dict), "Verification metadata required")
    require(record.get("status") == "verified", "Source verification required")
    require(nonblank(record.get("reviewer")), "Source reviewer required")
    timestamp(record.get("verified_at"))


def sibling(path, name):
    require(nonblank(name) and not Path(name).is_absolute(), "Local source filename required")
    result = (path.parent / name).resolve()
    require(result.parent == path.parent.resolve(), "Source must be in dataset directory")
    return result


def checked_bytes(path, name, digest):
    require(
        isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest),
        "Invalid source SHA-256",
    )
    raw = sibling(path, name).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == digest, "Source SHA-256 mismatch")
    return raw


def validate_document(path, doc):
    """Validate metadata before any benchmark database/index is created."""
    require(type(doc.get("synthetic")) is bool, "Synthetic flag must be boolean")
    require(nonblank(doc.get("title")), "Document title required")
    require(doc.get("language") in COMPONENT_LANGUAGES, "Invalid document language")
    require(
        doc.get("original_language") == doc["language"],
        "Native document original language must match document language",
    )
    corpus = doc.get("corpus")
    require(isinstance(corpus, dict), "Corpus metadata required")
    raw = checked_bytes(path, corpus.get("path"), corpus.get("sha256"))
    require(
        corpus.get("encoding") == "utf-8"
        and corpus.get("newline") == "LF"
        and corpus.get("offset_unit") == "unicode_code_point"
        and corpus.get("unicode_normalization") == "none",
        "Unsupported corpus encoding/offset policy",
    )
    require(b"\r" not in raw, "Corpus must use LF newlines")
    text = raw.decode("utf-8")
    start, end = corpus.get("document_start"), corpus.get("document_end")
    require(
        type(start) is int and type(end) is int and 0 <= start < end <= len(text),
        "Invalid complete document boundaries",
    )
    require(bool(doc.get("chunks")), "Document chunks required")
    for chunk in doc["chunks"]:
        ref = chunk.get("source_ref", {})
        require(isinstance(ref, dict), "Chunk source reference required")
        require(
            ref.get("path") == corpus["path"]
            and type(ref.get("start")) is int
            and type(ref.get("end")) is int
            and start <= ref["start"] < ref["end"] <= end,
            "Chunk outside document corpus boundaries",
        )
    if doc["synthetic"]:
        require(nonblank(doc.get("synthetic_note")), "Synthetic document explanation required")
        return

    language = doc.get("language_verification")
    verified(language)
    require(nonblank(language.get("basis")), "Original-language evidence required")
    url(language.get("evidence_url"))
    publication = doc.get("publication")
    require(isinstance(publication, dict), "Publication metadata required")
    authors = publication.get("authors")
    require(
        isinstance(authors, list) and all(nonblank(a) for a in authors),
        "Invalid source authors",
    )
    require(bool(authors) or nonblank(publication.get("authorship_note")), "Authorship required")
    require(nonblank(publication.get("publisher")), "Publisher required")
    url(publication.get("source_url"))
    kind = publication.get("publication_kind")
    require(kind in {"original", "republication"}, "Publication origin must be established")
    if kind == "republication" or publication.get("upstream_url") is not None:
        url(publication.get("upstream_url"))
    published, precision = (
        publication.get("publication_date"),
        publication.get("publication_date_precision"),
    )
    if published is None:
        require(precision is None, "Unknown date must have null precision")
    else:
        require(isinstance(published, str), "Invalid publication date")
        patterns = {"day": r"\d{4}-\d{2}-\d{2}", "month": r"\d{4}-\d{2}", "year": r"\d{4}"}
        require(
            precision in patterns and re.fullmatch(patterns[precision], published),
            "Invalid publication date precision",
        )
        try:
            date.fromisoformat(published + {"day": "", "month": "-01", "year": "-01-01"}[precision])
        except ValueError:
            raise ValueError("Invalid publication date") from None

    rights = doc.get("rights")
    verified(rights)
    require(nonblank(rights.get("rights_holder")), "Rights holder required")
    require(
        nonblank(rights.get("license_id")) or nonblank(rights.get("permission_reference")),
        "Licence or permission required",
    )
    if nonblank(rights.get("license_id")):
        url(rights.get("license_url"))
    evidence = rights.get("evidence")
    require(
        isinstance(evidence, list) and bool(evidence) and all(nonblank(e) for e in evidence),
        "Rights evidence required",
    )
    require(
        isinstance(rights.get("conditions"), list)
        and all(nonblank(c) for c in rights["conditions"]),
        "Rights conditions required",
    )
    uses = rights.get("allowed_uses", {})
    require(isinstance(uses, dict), "Allowed uses required")
    require(
        uses.get("local_storage") is True and uses.get("text_redistribution") is True,
        "Storage and redistribution permission required",
    )
    require(
        all(
            uses.get(k) is None or type(uses[k]) is bool
            for k in ("transcription", "external_embedding_processing")
        ),
        "Invalid permission flag",
    )
    source = doc.get("source_artifact")
    require(isinstance(source, dict), "Source artifact required")
    checked_bytes(path, source.get("local_file"), source.get("sha256"))
    timestamp(source.get("acquired_at"))
    require(
        source.get("media_type") in {"application/pdf", "text/html", "text/plain"},
        "Unsupported source media type",
    )
    scope = doc.get("scope", {})
    require(isinstance(scope, dict), "Source scope required")
    require(
        scope.get("kind") in {"complete_article", "complete_document"}, "Complete scope required"
    )
    if source["media_type"] == "application/pdf":
        first, last = scope.get("pdf_page_start"), scope.get("pdf_page_end")
        require(
            type(first) is int and type(last) is int and 1 <= first <= last,
            "Invalid PDF page boundaries",
        )
    else:
        require(
            nonblank(scope.get("start_anchor")) and nonblank(scope.get("end_anchor")),
            "Source boundary anchors required",
        )
    extraction = doc.get("extraction")
    require(
        isinstance(extraction, dict) and extraction.get("verified") is True,
        "Verified extraction required",
    )
    require(
        extraction.get("method") in {"publisher_unicode", "pdf_text", "ocr", "manual"},
        "Invalid extraction method",
    )
    require(nonblank(extraction.get("reviewer")), "Extraction reviewer required")
    timestamp(extraction.get("verified_at"))
    if extraction["method"] in {"ocr", "manual"}:
        require(uses.get("transcription") is True, "Transcription permission required")
    history = extraction.get("correction_history")
    require(isinstance(history, list), "Transcription history required")
    for event in history:
        require(isinstance(event, dict), "Invalid transcription event")
        require(
            all(nonblank(event.get(k)) for k in ("source_locator", "reason", "reviewer")),
            "Incomplete transcription event",
        )
        require(
            isinstance(event.get("before"), str)
            and isinstance(event.get("after"), str)
            and event["before"] != event["after"],
            "Invalid transcription correction",
        )
        timestamp(event.get("corrected_at"))


def validate_query(query, document):
    components = query.get("language_components")
    if query["language"] == "mixed":
        require(
            isinstance(components, list)
            and all(isinstance(c, str) for c in components)
            and len(components) >= 2
            and len(set(components)) == len(components)
            and set(components) <= COMPONENT_LANGUAGES,
            "Mixed query requires distinct language components",
        )
    elif components is not None:
        require(components == [query["language"]], "Query language components mismatch")
    require(
        set(query["relevance"]) == {c["id"] for c in document["chunks"]},
        "Every document chunk requires a relevance judgment",
    )
    if query["no_evidence"]:
        require(nonblank(query.get("no_evidence_reason")), "No-evidence reason required")


def validate_external_processing(data):
    """Additional gate for real-source Gemini processing; never infer permission."""
    if data.get("schema_version") == 2:
        for doc in data["documents"]:
            if not doc["synthetic"]:
                require(
                    doc["rights"]["allowed_uses"].get("external_embedding_processing") is True,
                    "External embedding processing permission required",
                )
