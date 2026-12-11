# ADR-004: First-party authentication and refresh sessions

- **Status:** Accepted for Phase 3 implementation
- **Date:** 2026-11-12

## Context

Phase 0 left first-party authentication versus an external identity provider open. Phase 3 requires user-owned data foundations and the approved application has no existing identity provider or email service.

## Decision

- Store normalized unique emails and Argon2id password hashes in PostgreSQL.
- Issue signed HS256 access tokens with a 15-minute lifetime; keep these tokens in frontend memory.
- Issue high-entropy opaque refresh tokens in HttpOnly, SameSite=Strict cookies. Mark them Secure outside local development. Store only SHA-256 token digests in PostgreSQL.
- Rotate refresh tokens on each refresh. Track a token family and revoke the family if a revoked token is reused. Check active session family on protected requests so logout/reuse invalidates issued access tokens too.
- Require exact configured Origin on login, registration, refresh and logout, and allow credentialed CORS only for that origin.
- Add process-local auth request limits without introducing Redis. Replace with a shared rate-limit store before multi-worker deployment.
- Defer email verification and password recovery until the planned email delivery phase.

## Consequences and limits

The API requires a server-side `AUTH_SECRET_KEY` of at least 32 characters. The development example is deliberately invalid and must be replaced with generated random material. Password reset and email verification are unavailable until mail delivery is approved.

The current rate limiter stores counters in each API process. A restart clears its counters, and multiple workers do not share them: a caller can reach each worker's independent quota, so the effective limit can scale with the worker count. Before multi-worker or public production deployment, use a shared rate-limit store with atomic counter/expiry operations, consistent client identity handling behind the trusted proxy, and monitoring for rate-limit failures. Production also requires HTTPS, secure secret injection, backups and monitoring controls.
