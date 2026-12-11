# ADR-003: Frontend runtime and package manager

- **Status:** Accepted for Phase 1
- **Date:** 2026-11-11

## Context

The available frontend runtime is Node.js 24.15.0 and npm 11.12.1. Current Vite supports Node 20.19+ or 22.12+ and current Vite releases test LTS lines; Node 24 is Active LTS in the current lifecycle. React 19 is current stable documentation. Reproducible installs require a committed lockfile.

## Decision

Use Node 24 and npm 11, with the engine range recorded in `frontend/package.json`. Use the Vite 8 line, React 19, TypeScript, React Router, Axios and TanStack Query. Commit `package-lock.json` and use `npm ci` for clean installs. The starter includes only packages required for the shell/API check; Tailwind, shadcn/ui and Motion remain for Phase 2's design foundation.

## Consequences

Vite 8 uses Node 24 successfully when tested by the lockfile/build checks. Node 24's short odd/even release cycle means keep current patch updates; package engines require npm 11. Keep React/Vite majors pinned through lockfile and perform deliberate upgrades.

## Verification references

- [Vite getting started](https://vite.dev/guide/)
- [Vite supported releases](https://vite.dev/releases)
- [React versions](https://react.dev/versions)
- [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
