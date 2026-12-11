# ADR-001: Backend Python runtime

- **Status:** Accepted for Phase 1
- **Date:** 2026-11-11

## Context

Python 3.12 and 3.13 are both maintained runtimes. Current project dependencies include FastAPI/Pydantic, SQLAlchemy, Alembic and Psycopg; later phases add OCR, document parsers, Chroma and AI SDKs, where native wheels and vendor support can lag a new interpreter. Python 3.14.4 is installed locally but was not part of the requested comparison baseline.

## Decision

Target CPython 3.12 for Phase 1 (`requires-python >=3.12,<3.13`, `.python-version` set to `3.12`). Keep the runtime choice reviewable before OCR/vector dependencies are introduced.

## Alternatives considered

- **Python 3.13:** supported by core candidates such as SQLAlchemy and Pydantic; offers a newer runtime and longer runway. It remains a reasonable later upgrade after the Phase 4/5 native/AI dependency matrix is tested.
- **Python 3.12:** selected as a conservative compatibility baseline across likely document-processing integrations while remaining maintained.

## Consequences

The installed Python 3.14.4 is not used to build the backend environment. A Python 3.12 interpreter must be installed or obtained through an approved runtime manager before local backend checks. Reevaluate when adding native OCR/Chroma/model packages.

## Verification references

- [Python version status](https://devguide.python.org/versions/)
- [SQLAlchemy 2.0 changelog](https://docs.sqlalchemy.org/en/20/changelog/changelog_20.html)
- [Alembic front matter](https://alembic.sqlalchemy.org/en/latest/front.html)
- [Psycopg supported versions](https://www.psycopg.org/)
