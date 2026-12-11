# Document API

All document endpoints are under `/api/v1` and require an `Authorization: Bearer <access-token>` header. The API derives the owner from the authenticated token; clients cannot set `user_id`. The server does not return storage keys or local filesystem paths.

## Upload

`POST /documents` accepts one multipart field named `file` and returns `202 Accepted` with document metadata and the initial `uploaded` status.

Supported pairs are `.pdf` with `application/pdf`, `.docx` with `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, and `.txt` with `text/plain`. The backend checks extension, MIME, file signature/container and actual byte count. The default cap is 25 MiB and is configurable with `MAX_UPLOAD_SIZE_BYTES`.

Typical client errors:

- `400`: empty upload or unsafe filename.
- `413`: upload exceeds the configured size.
- `415`: unsupported extension, incorrect MIME or mismatched file content.
- `401`: missing or invalid access token.

## Read and process

- `GET /documents` returns the current user's documents, newest first.
- `GET /documents/{id}` returns owner-scoped metadata/status and extracted segment count.
- `GET /documents/{id}/content` returns `{ id, processing_status, processing_error, segments }`.
- `GET /documents/{id}/file` streams the original as an attachment after the ownership check.

Text segments include `ordinal`, `text`, `source_kind`, `source_index` and nullable `page_number`. PDF segments preserve one-based page numbers. DOCX segments preserve paragraph/table-row order, and TXT segments preserve original line numbers. No page number is invented for DOCX or TXT.

Status values are `uploaded`, `processing`, `completed` and `failed`. Parsing errors use safe explanatory messages; implementation paths and parser stack traces are not returned. A document with no extractable text, an encrypted PDF, or a malformed supported file reaches `failed` and remains available for inspection/deletion. OCR is not performed.

## Delete

`DELETE /documents/{id}` removes the owner's original file and cascades through associated text segments; it returns `204 No Content`. An unknown or another user's ID returns `404` for metadata, content, file download and delete, avoiding an ownership oracle.

## Activity

`GET /activity` requires the same bearer token and returns only the authenticated user's recorded document events. The response contains `items`, `limit`, `offset` and filtered `total`. Use `limit` from 1 to 100 (default 50), `offset` for pagination (default 0), and optional `search` to match a document name or event title.

Events are recorded for document upload, processing completion, processing failure and deletion. Each event stores the owner, document UUID, original filename snapshot, event type and timestamp. The snapshot lets deletion remain visible without retaining document contents or storage paths. A unique owner/document/event constraint prevents duplicate terminal events on repeat processing calls. Events are not backfilled for actions completed before this migration.

## Processing and storage limits

The development implementation stores files in a private local directory (default `backend/data/documents`) and runs extraction in a FastAPI background task. This does not add Redis or Celery. The task is not durable across process restarts and is not shared by multiple workers. A production queue, retry/recovery policy, object-storage provider, encryption and retention policy remain to be decided.
