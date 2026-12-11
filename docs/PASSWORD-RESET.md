# Password recovery: configuration and operation

Implementation is complete; real email delivery is **not verified** until you supply
and verify your external Resend configuration. No emails were sent during automated
tests. No existing account was reset. This feature does not implement email verification
or reminders.

## Required backend configuration

Put these in `backend/.env` locally or your backend secret manager in production:

| Variable | Required setup |
| --- | --- |
| `RESEND_API_KEY` | Your Resend sending-only API key, restricted to your verified domain. No default. |
| `EMAIL_FROM` | A plain sender email address on your verified Resend domain. No default. |
| `` PASSWORD_RESET_URL| Full frontend URL ending in `/reset-password`, no query or fragment. |
| `FRONTEND_ORIGIN` | Same scheme and host/port as the reset URL and the actual frontend. |
| `PASSWORD_RESET_MINUTES` | 5-120 minutes; default 30, measured from the request, not eventual delivery. |
| `EMAIL_TIMEOUT_SECONDS` | Bounded provider timeout, default 10, maximum 30 seconds. |
| `DATABASE_URL` | Existing PostgreSQL database; same for API and worker. |
| `AUTH_SECRET_KEY` | Existing server-side signing secret; also used to HMAC rate-limit keys. |
| `APP_ENV` | `development` locally; `production` in production. |

Never put secrets in `VITE_*` variables. No sender identity or credentials are supplied
by this repository. Create a Resend account, verify a domain and its DNS records,
choose your own sender, and provision a sending-only key. Disable open and click
tracking for password-recovery mail so links are not rewritten or tracked.
Official references: [send email](https://resend.com/docs/api-reference/emails/send-email),
[domain setup](https://resend.com/docs/dashboard/domains/introduction).

Local reset URL: `http://127.0.0.1:5173/reset-password` when using that frontend origin.
HTTP is accepted only for loopback hosts in explicit development mode. Production
requires HTTPS. URLs from the incoming request or Host header are never used to
construct emails.

## Migration and processes

Back up your database and deploy the additive migration through your normal release
procedure. It creates only `password_resets` and `password_reset_rate_buckets`; existing
users and content tables are unchanged. Previous migrations are preserved.

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -m alembic upgrade head
```

Run the API normally, and run this **separate worker** using the same configuration:

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -m app.password_reset_worker
```

`--once` processes at most one eligible request and exits. In production supervise
and restart the worker with your process manager. Multiple workers are supported via
PostgreSQL row locks and `SKIP LOCKED`. Monitor `delivery_failed` and
`worker_unavailable` status logs, queued-job age and failed counts. No email recipient,
password, raw token, hash, provider response, or connection string is logged by the
worker. An `accepted` status means Resend accepted the API request, not inbox delivery.
Use Resend's delivery/bounce dashboard for delivery verification; delivery webhooks
are not implemented here. Do not claim delivery solely from the frontend confirmation.

The API remains enumeration-safe on provider failure because provider delivery occurs
after the uniform `202` acknowledgement. Missing email configuration returns the same
`503` for all addresses, without querying account existence. Queue writes survive API
restarts. Without a running worker, requests remain queued until expiration.

## Tokens, failure handling and concurrency

Tokens have 256 random bits and are sent only to the account's registered address.
The database stores SHA-256 hashes; pending delivery records have no token yet. Raw
tokens exist only in worker memory, the intended email, and the reset page's memory.
They are never returned in an API response or persisted in browser storage.
Links use `#token=...`, not query parameters. The page replaces the URL after capture
and the frontend sends a no-referrer policy. Refreshing the scrubbed page loses the
in-memory token; reopen the email link to try again. Do not add third-party analytics
or request-body logging to recovery pages/endpoints; configure reverse proxies, APM,
error reporting and database logging to redact credentials and POST bodies. Do not
enable SQL parameter logging. Serve the SPA with fallback routing for both new pages,
HTTPS, no-store caching for recovery HTML, and a restrictive deployment CSP.

New requests revoke previous pending/sent/failed requests. Consumption checks the
account is active and the credential is unexpired and sent. A user-row lock serializes
requests, delivery, consumption, login and refresh. Reset changes the Argon2id password,
consumes the token and revokes existing sessions within one transaction. Session-family
checks make old access tokens unusable too. New-password logins after reset remain valid.
A failed transaction leaves the old password/token/session state intact.

Provider failures clear the unusable token hash and retry at most three times with
60/120-second backoff, within the original expiry. Each retry gets a new random token.
Email sending and PostgreSQL commits cannot be one atomic operation: a timeout or crash
after provider acceptance may result in a duplicate email or an unusable earlier link.
Only the last committed, unexpired token can work. Users can request another link if
needed. The worker holds the account lock during the bounded network call; authentication
for that account may wait for the provider timeout. Idle workers remove only recovery
records expired for two days and old rate buckets; they never remove user content.

Rate limits for these endpoints are shared across API workers through PostgreSQL:
10 forgot requests per IP/hour, 3 per normalized email/hour (including unknown emails),
30 reset attempts per IP/15 minutes. Fixed-window boundaries can permit short bursts.
Keys are HMACs rather than raw emails/IPs. Configure the reverse proxy's trusted forwarded
IP handling and infrastructure-wide abuse protection; never trust arbitrary client-supplied
forwarded headers. Existing login/registration rate limiting is unchanged and remains
process-local, so shared edge limits are necessary for multi-worker production deployments.

## Verification without real mail or user-data changes

```powershell
Set-Location C:\Projects\DocumindAI\backend
.\.venv\Scripts\python.exe -m pytest -q tests/test_password_reset.py tests/test_auth.py tests/test_dev_reset_password.py
$env:RESET_TEST_POSTGRES = "1"
.\.venv\Scripts\python.exe -m pytest -q tests/test_password_reset_postgres.py
Remove-Item Env:\RESET_TEST_POSTGRES
```

The opt-in PostgreSQL tests use existing local database configuration without printing
credentials. They create a random `test_password_reset_*` schema, run the migration
upgrade functions in it, check model drift and concurrency, and drop only that schema.
They do not migrate or reset the normal application schema or its data. The account used
for these local tests needs schema-creation permission. Never run them on production.
Other automated tests use SQLite and fake email delivery. Concurrent correctness is
verified by the PostgreSQL tests, not inferred from SQLite.

To verify real email later, configure Resend and the worker, request a link for an account
you control, check Resend acceptance/delivery and the received link, then deliberately
choose whether to complete a reset. This has not been done automatically for your account.
The development-only recovery command is preserved and still rejects production.
