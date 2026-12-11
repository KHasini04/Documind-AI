# ADR-005: Phase 4 document storage and processing

- **Status:** Accepted for local development; production choices remain open
- **Date:** 2026-11-13

## Context

Phase 0 identified PyMuPDF/python-docx and proposed Redis/Celery workers and object storage, but the queue and storage provider were left unresolved. The Phase 4 brief explicitly prohibits introducing infrastructure without a finalized decision. The supported formats are PDF, DOCX and TXT, with source provenance retained for later citations.

## Decision

- Store originals in a private local directory (`DOCUMENT_STORAGE_DIR`, default `backend/data/documents`) outside frontend static/public content. Use generated UUID storage keys under a UUID owner directory; preserve only the validated original filename as metadata.
- Keep file operations behind a `DocumentStorage` protocol and a single storage factory. The development adapter is local filesystem only; a future private object-store adapter can provide temporary extraction materialization and streaming download without changing routes or the extraction interface.
- Use a configurable 25 MiB upload limit by default. Check extension, exact supported MIME type, filename safety, byte count and file signature/container before recording the document.
- Persist document state in PostgreSQL and extracted ordered segments in `document_text_segments`. PDFs store one-based page numbers; DOCX stores paragraph/table-row order; TXT stores source line numbers without fabricated page numbers.
- Lock PyMuPDF 1.28.2 for PDF text/page extraction, python-docx 1.2.0 for DOCX paragraph/table content, and charset-normalizer 3.5.2 plus UTF-8/BOM and Windows-1252 fallback for TXT. Empty, corrupted, encrypted or textless files receive safe failure states; no OCR is done.
- Use FastAPI background tasks behind the replaceable processing module for local development. Claim only documents in `uploaded` state so duplicate task execution does not duplicate segments. Do not install Redis/Celery until a durable queue is selected.

## Consequences and limits

In-process tasks are not durable, do not survive an API process restart, and are not shared between multiple workers. A durable broker/worker, retry policy, stale-state recovery and worker concurrency controls are required before production scale. Local storage relies on host filesystem permissions and disk protection; hosted storage, encryption, retention and backup/deletion policies remain open decisions.

PyMuPDF is used as specified by the architecture. The upstream project is offered under AGPL or a commercial license; confirm the project's distribution/deployment obligations before commercial release. See the [PyMuPDF licensing information](https://pymupdf.readthedocs.io/en/latest/about.html).

## Compatibility evidence

- PyMuPDF's official installer documents Stable ABI wheels beginning at Python 3.11 that work on later Python versions, including Python 3.12: [installation documentation](https://pymupdf.readthedocs.io/en/latest/installation.html).
- `python-docx` declares Python `>=3.9` and depends on `lxml` and `typing_extensions`: [upstream project metadata](https://github.com/python-openxml/python-docx/blob/master/pyproject.toml).
