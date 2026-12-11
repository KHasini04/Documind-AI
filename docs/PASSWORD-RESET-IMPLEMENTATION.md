# Forgot Password / Reset Password implementation report

Implementation and automated verification are complete. External email setup and
normal-schema migration/deployment remain outstanding. Local email configuration
validation reports incomplete or invalid settings; no real email delivery was tested.
No existing account was reset, created or deleted. No existing documents or other
user content were modified. No dependencies or historical migrations were changed.

## Feature and architecture

- `POST /api/v1/auth/forgot-password`: origin-checked, rate-limited request acceptance;
  identical public response for known, unknown and inactive accounts. Queues durable
  delivery only for an active account. It never claims email delivery succeeded.
- `POST /api/v1/auth/reset-password`: accepts the opaque credential and new password
  in a POST body; consumes the single-use credential and resets the password atomically.
- Frontend `/forgot-password` and `/reset-password` pages reuse existing auth styling,
  include validation/loading/error/success states and accessible show/hide controls.
  Login now includes a Forgot Password link. Invalid/expired/used links share one safe
  error with a new-link action. Back to Login reloads the app to discard stale auth state.
- Resend uses a reusable standard-library HTTPS adapter; no SDK/dependency added.
  A separate `python -m app.password_reset_worker` process drains durable requests.
  Provider responses, addresses, passwords and tokens are not logged.
- Migration `0007_password_reset`, following `0006_index_job_claim_leases`, adds
  `password_resets` (user FK with cascade, unique nullable token hash, expiry, delivery
  status/retry fields and indexes) and `password_reset_rate_buckets` (HMAC identifiers,
  counters/windows shared by API workers). No unrelated table changes.

## Security and transactions

Credentials contain 256 random bits; only SHA-256 hashes reach PostgreSQL. A new
request revokes previous outstanding links. Expiration defaults to 30 minutes from
request time. Raw tokens appear only in worker memory, the intended email and frontend
component memory. URL fragments keep them out of HTTP access logs; the page scrubs the
fragment and does not use localStorage/sessionStorage. Responses use no-store headers;
frontend referrers are disabled. Validation errors never echo credential inputs.

User locks precede session/reset-row locks in reset, delivery, login and refresh.
Concurrent attempts therefore have one winner; login/refresh cannot preserve an old
session by racing with reset. Argon2id hashing reuses the existing implementation.
Password mutation, token consumption and session revocation are one transaction.
Shared reset rate limits use PostgreSQL upserts. The existing development command is
preserved, still refuses production, and now also revokes email recovery credentials.
SQLAlchemy application connections suppress parameter values in diagnostics.

The existing RAG schema-drift test initially failed because its hard-coded upgrade
list ended at 0006. It now applies/downgrades 0007 as well, retaining its full no-drift
assertion. No RAG production behavior was changed.

## Exact verification results

| Verification | Actual result |
| --- | --- |
| Focused recovery/authentication plus existing persistence tests | 71 passed in 11.43s |
| Full backend, default test configuration | 307 passed, 14 skipped, 94 warnings in 39.55s |
| Separate opt-in PostgreSQL reset tests, final rerun | 8 passed in 4.12s |
| Ruff lint: app, tests, migrations | Passed |
| Ruff formatting: app, tests, migrations | Passed; 82 files already formatted |
| Full frontend Vitest | 39 passed, 6 test files, 32.91s |
| Frontend ESLint | Passed |
| Frontend TypeScript typecheck | Passed |
| Frontend production build | Passed |
| Prettier check of all changed frontend source files/index.html | Passed |
| Email configuration-only validation | Incomplete/invalid; real delivery disabled |

Focused backend command:
`python -m pytest -q tests/test_password_reset.py tests/test_auth.py tests/test_dev_reset_password.py tests/test_rag_persistence.py --tb=short`.
Full backend command: `python -m pytest -q -rs --tb=short`.
PostgreSQL command: set `RESET_TEST_POSTGRES=1`, run
`python -m pytest -q tests/test_password_reset_postgres.py --tb=short`, then remove the flag.
Frontend: `npm test -- --reporter=dot`, `npm run lint`, `npm run typecheck`, `npm run build`.
All Python commands used the existing backend virtual environment.

The default suite's 14 skips are eight new opt-in PostgreSQL tests plus six existing
RAG PostgreSQL tests. The new eight were run separately against PostgreSQL in newly
created random schemas; the six existing RAG PostgreSQL tests were not rerun separately.
All other backend tests use their existing SQLite/temp-file/fake-provider fixtures.
The 94 warnings are existing ChromaDB legacy embedding-function deprecations.

The PostgreSQL checks execute migration upgrade functions in isolated schemas and
compare all current models, verify concurrent single-use reset, concurrent requests,
reset versus login/refresh, exclusive worker claims, transaction rollback and atomic
shared rate limiting. The normal application schema was not migrated or reset.
No real mail, Gemini requests or private-document evaluation was performed.

## Remaining setup and operational limits

See [PASSWORD-RESET.md](PASSWORD-RESET.md) for exact commands and configuration.
Configure `RESEND_API_KEY`, `EMAIL_FROM`, `PASSWORD_RESET_URL`, matching
`FRONTEND_ORIGIN`, existing database/auth settings, and the proper `APP_ENV`.
Optional settings: `PASSWORD_RESET_MINUTES` and `EMAIL_TIMEOUT_SECONDS`.
Apply the additive migration and supervise the separate worker before enabling recovery.
Use a verified Resend sending domain, disable open/click tracking, and verify real
acceptance/delivery yourself before treating email delivery as operational.

Email acceptance and database commit cannot be atomic. Timeouts or process crashes may
produce duplicate mail or an unusable earlier link; retries generate new tokens and
only the last committed unexpired token works. Delivery is retried up to three times;
no delivery webhooks are included. Worker logs distinguish provider acceptance from
failure, not inbox delivery. Account authentication can wait during the bounded send.
The frontend intentionally does not disclose per-account delivery outcomes.

Production still needs HTTPS, SPA route fallback, suitable security/cache headers,
body/secret redaction in proxy/APM logging, trusted proxy-IP configuration and worker
monitoring. Existing login/registration rate limiting is process-local; shared edge
limits are needed for multi-worker deployment. The new recovery limits are database-backed.
No live-provider or visual-browser verification is claimed; UI validation was automated.

## Changed source and documentation files

- `.env.example`
- `README.md`
- `backend/app/api/v1/router.py`
- `backend/app/api/v1/routes/auth.py`
- `backend/app/api/v1/routes/password_reset.py`
- `backend/app/core/config.py`
- `backend/app/db/session.py`
- `backend/app/dev_reset_password.py`
- `backend/app/models/__init__.py`
- `backend/app/models/password_reset.py`
- `backend/app/modules/email_delivery.py`
- `backend/app/modules/password_reset.py`
- `backend/app/password_reset_worker.py`
- `backend/migrations/versions/0007_password_reset.py`
- `backend/tests/test_password_reset.py`
- `backend/tests/test_password_reset_postgres.py`
- `backend/tests/test_rag_persistence.py`
- `frontend/index.html`
- `frontend/src/app/App.tsx`
- `frontend/src/app/App.test.tsx`
- `frontend/src/features/auth/AuthPages.tsx`
- `frontend/src/features/auth/PasswordResetPages.tsx`
- `frontend/src/features/auth/PasswordResetPages.test.tsx`
- `frontend/src/lib/api.ts`
- `frontend/src/lib/api.test.ts`
- `docs/API-AUTHENTICATION.md`
- `docs/development-password-reset.md`
- `docs/PASSWORD-RESET.md`
- `docs/PASSWORD-RESET-IMPLEMENTATION.md`

Frontend build outputs and normal test/tool caches were regenerated; they are not source changes. The directory has no Git repository, so no commit or Git diff was created.
