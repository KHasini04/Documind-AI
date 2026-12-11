# ADR-002: Local development topology for Phase 1

- **Status:** Accepted for Phase 1
- **Date:** 2026-11-11

## Context

The initial environment inspection did not detect Docker, PostgreSQL CLI, or Redis on PATH. Phase 1 needs a frontend, an API, and PostgreSQL connection/migration configuration, but it does not yet need background workers, Redis or Chroma.

## Decision

Run the React/Vite frontend and FastAPI API as local processes. Use an independently installed local PostgreSQL server for database connectivity and migrations. Do not add Redis, Celery, Chroma or Docker Compose in this phase; introduce the queue/vector services only when their owning phases need them. The Vite dev server proxies `/api` to the local FastAPI process.

## Consequences

The skeleton starts without database connectivity for its liveness endpoint. Database-backed features and applying migrations require PostgreSQL 15+ (recommended current supported major) running locally and a database created from the documented URL. This environment did not establish whether a server is installed; users must verify it. An optional containerized local profile can be considered later if Docker becomes available and the project benefits from it.

## Verification references

- [PostgreSQL supported versions](https://www.postgresql.org/support/versioning/)
- [Vite server options](https://vite.dev/config/server-options)
