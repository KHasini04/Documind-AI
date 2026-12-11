# DocuMind AI

DocuMind AI is a multilingual document intelligence and deadline management platform. Phase 4 adds authenticated PDF, DOCX and TXT upload, private local storage, source-preserving text extraction, document status and extracted-text viewing. RAG, AI chat, OCR, deadline extraction and reminder delivery remain out of scope.

## Requirements

- Node.js 24.x and npm 11.x.
- CPython 3.12.x and `uv`.
- PostgreSQL 15 or newer.
- PyMuPDF, python-docx and charset-normalizer are installed from the backend lockfile.

## Local configuration

The backend reads `.env` from its working directory (`backend/`). A local `backend/.env` already containing database settings should be edited in place rather than replaced.

1. Use `.env.example` as a reference. Ensure `FRONTEND_ORIGIN` is the exact browser origin used by Vite (`http://127.0.0.1:5173` with the default dev command).
2. Set the backend `DATABASE_URL` to your local PostgreSQL URL. Keep it in the ignored `backend/.env`; do not commit it.
3. Generate an independent signing key:

   ```powershell
   python -c "import secrets; print(secrets.token_urlsafe(48))"
   ```

   Put its output in `backend/.env` as `AUTH_SECRET_KEY=...`. Do not put it in a `VITE_*` variable. Authentication requests fail with a clear 503 configuration error until a valid key of at least 32 characters is set. Production requires HTTPS so the refresh cookie is marked `Secure`.

Configuration variables:

| Variable | Purpose |
|---|---|
| `APP_ENV` | Environment; `production` enables the cookie `Secure` flag. |
| `APP_NAME`, `API_HOST`, `API_PORT` | Service name and bind address. |
| `FRONTEND_ORIGIN` | Exact allowed frontend origin; also used for Origin checks. |
| `DATABASE_URL` | Server-only SQLAlchemy PostgreSQL connection URL. |
| `AUTH_SECRET_KEY` | Server-only random key used to sign short-lived access tokens. |
| `ACCESS_TOKEN_MINUTES` | Access-token lifetime (default 15 minutes). |
| `REFRESH_TOKEN_DAYS` | Rotating refresh-session lifetime (default 14 days). |
| `AUTH_COOKIE_NAME` | Name of the HttpOnly refresh cookie. |
| `DOCUMENT_STORAGE_DIR` | Private local storage root; relative paths resolve from `backend/` (default `data/documents`). |
| `MAX_UPLOAD_SIZE_BYTES` | Maximum upload size in bytes (default 26,214,400 / 25 MiB). |
| `VITE_API_BASE_URL` | Public API base URL only; never store credentials here. |

## Run locally

Apply the database migration after PostgreSQL is configured:

```powershell
cd backend
python -m uv sync --extra dev --python 3.12
python -m uv run alembic upgrade head
```

Start the API in a terminal:

```powershell
cd backend
python -m uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The Vite development server proxies `/api` requests to the API:

```powershell
cd frontend
npm ci
npm run dev
```

Open `http://127.0.0.1:5173`. Create an account at `/register`, then sign in at `/login`. The API is available at `http://127.0.0.1:8000`; OpenAPI docs are at `/docs`.

## Authentication design

- `POST /api/v1/auth/register` creates an account with a normalized, unique email and an Argon2id password hash.
- `POST /api/v1/auth/login` returns a short-lived access token and sets a rotating refresh token in an HttpOnly, SameSite=Strict cookie.
- `POST /api/v1/auth/refresh` rotates the refresh token and detects reuse of revoked tokens; reuse revokes the token family.
- `POST /api/v1/auth/logout` revokes the refresh-token family and clears the cookie.
- `GET /api/v1/auth/me` and `PATCH /api/v1/auth/me` require a bearer access token.

The frontend keeps access tokens in memory only. Refresh tokens are not readable by browser JavaScript. Unsafe cookie-authenticated endpoints require the configured exact `Origin`, in addition to credentialed CORS allowlisting. Authentication rate limits are process-local to avoid adding Redis to the local topology; deploy behind a shared rate-limit store before running multiple API workers.

Password recovery is implemented with single-use tokens and a Resend delivery worker. See [password recovery setup](docs/PASSWORD-RESET.md) before enabling it. Real delivery requires your Resend credentials, verified sender and a running worker; the API does not return reset tokens. Email verification and profile email changes remain deferred. Accounts are created unverified.

## Document upload and processing

After applying the current Alembic migrations and signing in, open **My Documents** and choose or drop a PDF, DOCX or TXT file. The API checks the filename, extension, declared MIME type, actual file signature and configured size limit. It generates a UUID-based storage key and stores the original in a private directory outside the frontend. Never place `DOCUMENT_STORAGE_DIR` under `frontend/public`.

The upload endpoint returns `202 Accepted` with the initial `uploaded` status. FastAPI's local background task changes the state to `processing`, extracts text and records ordered text segments, then marks the document `completed` or `failed`. PDF segments retain their one-based page number. DOCX segments retain paragraph/table-row order, and TXT segments retain source line numbers; neither receives invented page numbers. The My Documents screen polls while a file is processing and can show the extracted content and source labels.

Scanned PDFs and pages without text are not OCR'd; a document with no extractable text is marked failed with a safe explanation. Password-protected PDFs are unsupported. DOCX packages have additional expanded-size and member-count checks. The local background task is not durable: a process restart can leave a record in `uploaded` or `processing`, and multiple workers do not share a queue. A production job system and recovery/retry policy must be selected before scaling. Local files rely on filesystem permissions and host disk protection; storage encryption, retention and hosted object-storage provider remain deployment decisions.

PyMuPDF is included because Phase 0 specifies it for PDF extraction. Its upstream project is available under AGPL or a commercial license; confirm the applicable license before commercial deployment. See [ADR-005](docs/decisions/ADR-005-document-storage-and-processing.md).

For a manual smoke check, sign in with a test account, upload one synthetic text-bearing file of each supported type, wait until each status is **Ready**, open **View text** and confirm the displayed source labels (PDF page; DOCX paragraph/table row; TXT line). Then confirm deletion removes the item. Also try an unsupported extension, a MIME mismatch, a zero-byte file, an oversized file, a corrupted PDF, an encrypted PDF and a PDF with no text; these should be rejected or enter a safe **Failed** state. Use two synthetic accounts to confirm each sees only their own library.

Document endpoints are described in [API-DOCUMENTS.md](docs/API-DOCUMENTS.md):

- `POST /api/v1/documents` uploads an authenticated file and schedules extraction.
- `GET /api/v1/documents` lists only the current user's documents.
- `GET /api/v1/documents/{id}` returns the owner's metadata and current status.
- `GET /api/v1/documents/{id}/content` returns extracted segments and provenance.
- `GET /api/v1/documents/{id}/file` downloads the original as an attachment.
- `DELETE /api/v1/documents/{id}` removes the private file, metadata and extracted segments.
- `GET /api/v1/activity` returns the authenticated user's recorded document events, with search and pagination.

## Embedding provider foundation

The backend has a provider-neutral embedding interface and a Gemini Embedding 2 adapter. It is not yet connected to document indexing, vector storage, retrieval or chat. Normal application startup and tests do not need a Gemini API key; configure `EMBEDDING_API_KEY` only in the ignored `backend/.env` before explicitly calling the provider. Never use a `VITE_*` variable for provider credentials.

The initial model is `gemini-embedding-2` with 768 output dimensions. Changing the model or dimensions changes the embedding space and requires rebuilding the complete embedding index before comparing or searching vectors. Gemini Embedding 2 allows 8,192 input tokens; the adapter uses a conservative UTF-8 byte bound and rejects oversized inputs rather than truncating document text.

The local Chroma vector store persists under `backend/data/chroma/` by default. Configure `CHROMA_STORAGE_DIR`, `CHROMA_COLLECTION_NAME` and `CHROMA_UPSERT_BATCH_SIZE` in `backend/.env` when needed. The directory is ignored by Git and must remain private because it contains document chunks and vectors. Chroma collection metadata records the embedding model, dimensions and schema version; incompatible existing collections cause an error and are never reset automatically. Search requires an owner ID and applies it as a metadata filter. Until the indexing integration is added, the caller must provide vectors from the `EmbeddingProvider` interface and derive ownership from the document's PostgreSQL `user_id` relationship.

## Quality checks

Frontend (`frontend/`):

```powershell
npm run build
npm run lint
npm run typecheck
npm run test
npm run format:check
```

Backend (`backend/`):

```powershell
python -m uv run --extra dev ruff check app tests migrations
python -m uv run --extra dev ruff format --check app tests migrations
python -m uv run --extra dev pytest
python -m uv run alembic upgrade head --sql
```

The SQL command verifies generated migration DDL without changing a database. Apply changes with `alembic upgrade head` against the configured development database.

## Structure

```text
backend/app/api/v1/routes/  Versioned health and authentication endpoints
backend/app/core/          Configuration, security and auth rate limiting
backend/app/db/            SQLAlchemy base and session factory
backend/app/models/        Users, auth sessions, documents and extracted segments
backend/app/modules/documents/ Private storage, format extractors and processing lifecycle
backend/app/modules/rag/       Structure-aware chunking, indexing lifecycle and embedding providers
backend/app/schemas/       Validated request and safe response models
backend/migrations/        Alembic migration history
backend/tests/             Health, authentication and synthetic document tests
frontend/src/auth/         In-memory authentication context and route state
frontend/src/features/auth/ Login and registration screens
frontend/src/features/     Landing, workspace, settings and product screens
frontend/src/lib/           Credentialed API client and refresh handling
docs/decisions/             Architecture decisions
```

See [Phase 0 architecture](PHASE-0-ARCHITECTURE.md), [implementation plan](PHASE-0-IMPLEMENTATION-PLAN.md), and [architecture decisions](docs/decisions/).
