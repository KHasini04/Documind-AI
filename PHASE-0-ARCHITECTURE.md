# DocuMind AI — Phase 0 Architecture

**Status:** Planning only; no application implementation has started.  
**Date:** 11 November 2026

## Product boundary

DocuMind AI has two independently deployable-by-module capabilities in one product:

1. **Document Intelligence:** private document ingestion, multilingual retrieval, grounded answers and page citations.
2. **Deadline Intelligence:** candidate event extraction, user review and confirmation, and email reminders.

Both use shared identity, document records, file storage, operational configuration and observability. Deadline extraction may consume the document-processing output, but it does not call the RAG answer path or share its retrieval index. All reads and writes are scoped to the authenticated user. The system must say when evidence is insufficient and must preserve provenance from the original file through extraction, chunks, retrieval and displayed citations.

## Proposed repository layout

```text
documind-ai/
├── README.md
├── .env.example                  # names and safe local defaults only
├── .gitignore
├── docker-compose.yml            # local PostgreSQL, Redis, Chroma (decision pending)
├── docs/
│   ├── architecture.md
│   ├── implementation-plan.md
│   ├── decisions/                # short architecture decision records
│   └── operations.md
├── frontend/
│   ├── package.json
│   ├── vite.config.ts
│   ├── src/
│   │   ├── app/                  # router, providers, app shell
│   │   ├── components/           # shared UI and shadcn/ui primitives
│   │   ├── features/             # auth, documents, chat, reminders, activity, settings
│   │   ├── lib/                  # API client, query client, utilities
│   │   ├── styles/
│   │   └── main.tsx
│   └── public/
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── migrations/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/v1/               # versioned REST routers and schemas
│   │   ├── core/                 # settings, auth, logging, limits
│   │   ├── db/                   # SQLAlchemy models, sessions, repositories
│   │   ├── modules/
│   │   │   ├── auth/
│   │   │   ├── documents/        # upload, extraction, chunking, lifecycle
│   │   │   ├── rag/              # embedding, dense/BM25, RRF, answer/citations
│   │   │   ├── deadlines/        # extraction, review, confirmation
│   │   │   └── reminders/        # schedules, dispatch and delivery records
│   │   ├── integrations/         # Gemini, Chroma, object store, Resend
│   │   └── workers/              # Celery app and task entry points
│   └── tests/
└── infra/                        # deployment-specific configuration, later phase
```

This is a proposed structure, not a commitment to a monorepo deployment topology. Keep provider integrations behind small interfaces so model, storage and email implementations can be changed deliberately after evaluation. Keep HTTP handlers thin; put validation and business rules in module services. Keep database migrations checked in. Do not place secrets in source control or browser bundles.

## Component and data flow

```mermaid
flowchart LR
  U[Browser: React / TypeScript] -->|HTTPS REST, access token| API[FastAPI]
  API --> PG[(PostgreSQL: users, docs, events, reminders, usage)]
  API --> OBJ[(Private object storage: original files)]
  API -->|enqueue ingestion / extraction| R[(Redis broker)]
  R --> W[Celery workers]
  W --> OBJ
  W --> EX[Format extractors and OCR adapter]
  EX --> W
  W -->|embeddings| GEM[Gemini API]
  W --> CH[(Chroma: vectors and chunk metadata)]
  API -->|question / answer generation| GEM
  API --> CH
  API -->|BM25 and RRF| RET[RAG retrieval service]
  CH --> RET
  RET --> API
  API -->|candidate events| PG
  BEAT[Celery Beat] --> R
  R --> RW[Reminder worker]
  RW --> PG
  RW -->|transactional email| RES[Resend]
  RES --> RW
```

### Request and processing sequences

**Upload and ingestion:** the API authenticates the request, validates extension/MIME/content and configured size limits, creates an owner-scoped document row, and stores the original in private object storage. It enqueues a job using a stable document/job identifier and returns a processing status. A worker extracts per-page PDF text (PyMuPDF), DOCX text (python-docx), or TXT text; flags low-text PDF pages for the selected OCR adapter; detects language; and chunks with stable IDs and page/source spans. It persists extraction and status metadata, embeds/cache-checks chunks, and upserts vectors plus owner/document/page/chunk metadata into Chroma. Retries must be idempotent. A document is searchable only when its indexed state is complete.

**Question and answer:** the API verifies document ownership and access, applies per-user limits, and sends the question to a retrieval service. The service embeds the query with the compatible embedding model, obtains dense candidates from Chroma and lexical candidates from BM25, combines ranked lists using Reciprocal Rank Fusion, and applies an optional reranker only if evaluation supports it. The generator receives a bounded context with source identifiers and instructions to answer in the question's language, ground every factual claim, and abstain when the evidence is inadequate. The response contains answer text, evidence state and citation objects with document identity, page number and chunk/source reference. The UI renders citations and an explicit insufficient-evidence result. Retrieval filters must enforce user/document scope in the trusted backend; client-supplied IDs alone are never authorization.

**Deadlines and reminders:** after extraction, a separate deadline service may submit page-tagged text to Gemini Flash to propose event fields (title, date/time, timezone assumptions, source page/text, confidence). The API validates output and persists candidates as unconfirmed. The user reviews, edits or rejects them. Only confirmation creates reminder instances. A scheduler enqueues due instances; workers claim each instance with a database-backed idempotency key/unique constraint, send through Resend, and record attempt, provider result and final status. Retry policy distinguishes transient from permanent failures. Store instants in UTC and retain the user's IANA timezone and original date/time interpretation for display and scheduling.

### System of record and ownership

- **PostgreSQL:** canonical users, credentials/identity references, document metadata and processing state, event candidates/confirmed events, reminder schedules and deliveries, usage counters, and audit events. Use foreign keys and owner-scoped queries; consider PostgreSQL row-level security only after its operational implications are evaluated.
- **Object storage:** original uploads and, if retained, extraction artifacts. Use private buckets, random keys, least-privilege access and short-lived download authorization. Local development may use a compatible local service; the production provider remains undecided.
- **ChromaDB:** derived vector index and retrieval metadata, not the authority for ownership or document lifecycle. Every record carries tenant/user, document, chunk, page, language, and pipeline/model version metadata. Deletion and re-index operations must reconcile vectors with the canonical database.
- **Redis/Celery:** transient broker/cache and background task transport, not the durable source of reminder state. Database records remain authoritative for work completion and deduplication.
- **Gemini / Resend:** external processors. Send only the minimum required document text; avoid content logging. Record model/provider versions and usage metadata without storing secrets.

## API and frontend boundaries

Expose versioned JSON REST endpoints under `/api/v1`. Initial resource groups: `/auth`, `/documents` (upload, status, list, delete), `/chat` or `/documents/{id}/questions`, `/events` (candidate review/confirm/edit), `/reminders`, `/activity`, and `/settings`. Phase 3 selected first-party user/password accounts, signed short-lived access tokens, rotating refresh sessions and HttpOnly cookies; see [ADR-004](docs/decisions/ADR-004-authentication-sessions.md). Use a generated OpenAPI schema and a typed frontend API layer. TanStack Query owns server-state caching/invalidation; Axios centralizes API base URL, auth renewal behavior and error normalization. Never put Gemini, database, object storage or Resend credentials in Vite-exposed variables.

React Router provides the landing/authenticated page structure. Feature folders own page-level UI and hooks; shared UI primitives hold visual consistency. Build responsive, accessible states for empty, loading, processing, success, quota/error, and insufficient-evidence conditions. Keep motion subtle and honor reduced-motion preferences. Establish tokens, typography and navigation in the UI phase before feature pages accumulate one-off styling.

## Security and reliability controls

- Password handling and session/token design use maintained libraries and secure defaults as recorded in ADR-004. Email verification and account recovery remain deferred until email infrastructure is implemented.
- Enforce authorization in every API/service query and every storage/index operation. Test cross-user isolation at document, chat, event and reminder boundaries.
- Enforce upload allowlists, byte and page limits, content signature checks, safe generated object keys, parser timeouts/resource limits, and malware-scanning needs assessment. Treat extracted content as untrusted prompt input.
- Use TLS in hosted environments, secret manager/environment injection, redacted structured logs, data retention/deletion policies and database/object-store backups.
- Rate-limit login, upload, question, and expensive AI operations. Track per-user bytes, pages, tokens/provider usage and failures; reject or defer work at configurable quotas.
- Use bounded retries with backoff, task timeouts, idempotent ingestion, dead-letter/failed-job visibility, health/readiness endpoints and provider error mapping. Never claim production readiness until threat review, operational backup/restore, monitoring and deployment hardening are completed.
- Email reminders only. No push notification or Firebase Cloud Messaging path.

## Dependencies and compatibility checks

The following are architectural candidates from the brief, not yet pinned versions. Before Phase 1, check each candidate's current supported Python/Node versions, platform support, licensing, maintenance and compatibility, then lock versions and record the decision.

| Area | Candidate | Compatibility / evaluation points |
|---|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Motion, React Router, Axios, TanStack Query | Align current Vite Node requirement with supported Node LTS; verify Tailwind/shadcn setup generation and Motion package/API; lock compatible versions. |
| API | FastAPI, Pydantic, Uvicorn | Verify Python support and async client/database patterns; avoid blocking parsing/model calls in request workers. |
| Persistence | PostgreSQL, SQLAlchemy, Alembic | Choose supported PostgreSQL major and driver; migration strategy and JSON/timezone/index needs. |
| Queue | Redis, Celery, Celery Beat | Confirm broker/result-backend support, Windows local-development constraints, timezone behavior, scheduler singleton/HA design and retry semantics. |
| Vector retrieval | ChromaDB | Confirm server/client deployment, persistence, filtering, backup/restore, multi-user isolation and current Python compatibility. Do not treat metadata filters as sole authorization. |
| Dense embeddings / generation | Gemini Embedding 2 (planned), Gemini Flash (planned) | Verify exact model IDs, API/SDK availability, dimensions, language/document performance, limits, retention/data terms, quota and pricing before selection. Keep model IDs/configuration external. |
| Lexical retrieval | BM25 implementation (selection pending) | Compare maintenance, tokenization for English/Hindi/Telugu, index persistence and update/delete behavior; evaluate corpus-scale memory. |
| PDF / DOCX | PyMuPDF, python-docx | Check supported Python versions, native/system requirements, malformed-file behavior, licensing and page-preserving extraction. |
| OCR | Selection pending | Evaluate English/Hindi/Telugu quality, page-level confidence, layout, deployment/privacy, throughput, cost and GPU/system dependencies on representative scans. |
| Files | Object storage (provider pending) | Select local and hosted options; verify private access, lifecycle, encryption, size limits and deletion semantics. |
| Email | Resend | Verify API/SDK, domain verification, sending limits, templates, idempotency options, bounce handling and current price. |
| Quality / operations | test, lint, type-check, migration and observability tools (selection pending) | Pick maintained compatible tools in the foundation phase; include reproducible local setup and CI later. |

No live package/model/pricing verification has been performed in this Phase 0 inspection. Those details are time-sensitive and are explicit pre-implementation checks, not assumed facts.

## Open decisions to resolve at the phase gates

1. Deployment target and whether frontend/API/workers share one host or deploy separately.
2. Hosted PostgreSQL, Redis, Chroma and object-storage providers; local development topology and compose scope.
3. Exact Gemini model IDs/SDK, embedding dimensions, region, quotas, billing and data handling terms.
4. OCR engine based on a test set of born-digital and scanned English, Telugu and Hindi documents.
5. Chunking policy, overlap, table/layout strategy, BM25 library/tokenizers and retrieval evaluation metrics/test corpus.
6. Email sender/domain, verification and account recovery behavior; first-party authentication and session strategy were selected in Phase 3 (ADR-004).
7. Supported upload size/page limits, retention/deletion policy and treatment of encrypted or malformed files.
8. User timezone source and behavior when a document supplies a date but no time/timezone; reminder intervals and quiet-hour policy.
9. Email sender/domain, Resend account readiness, failure/bounce handling and reminder retry/expiry rules.
10. Whether extracted text is retained, for how long, and how user deletion cascades through files, relational records, Chroma and backups.
11. Usage quotas, free-tier expectations and how to present usage or quota exhaustion to users.

## Phase 0 environment observation

The workspace contained no visible project files or directories at inspection time. Available commands detected: Git 2.54.0, Python 3.14.4, Node.js 24.15.0 and npm 11.12.1. The `npm` PowerShell shim is blocked by the current execution policy; `npm.cmd` is available. Docker, `psql`, and `redis-server` were not detected on PATH. This does not prove the corresponding services are unavailable elsewhere. No dependencies were installed and no application files were generated. Before foundation work, choose a supported Python version after checking the selected dependency matrix; the installed Python 3.14.4 may be ahead of support for some candidates.

## Phase 0 exit criteria

- Proposed boundaries and communication paths are documented.
- Repository structure and sequence of phases are reviewable.
- Compatibility, cost, privacy and deployment decisions are called out rather than silently assumed.
- Implementation remains gated on the user's approval.
