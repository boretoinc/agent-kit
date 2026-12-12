---
name: qa-testing
description: Design, write, run, and debug tests across the full testing pyramid (unit, functional/API, integration with real databases, and end-to-end browser tests with Playwright), eliminate test flakiness, and map requirements to test coverage. Use when building a test plan, adding tests for a feature or bug fix, hardening QA before release, or diagnosing flaky tests.
---

# QA and test strategy

Goal: fast feedback on logic, high confidence on real boundaries (DB, HTTP, auth, UI), and zero flaky tests.

## Test pyramid

| Layer | Scope | Dependencies | When to write |
| --- | --- | --- | --- |
| **Unit** | Pure logic, parsers, validators, domain rules | None (mock only external I/O) | Every non-trivial function and bug fix |
| **Functional / API** | HTTP/RPC handlers, validation, authz, status codes | Real router + test DB or in-process app | Every endpoint: happy path, invalid input, unauthenticated, unauthorized (403/404) |
| **Integration** | Queries, migrations, queues, caches, third-party adapters | Real Postgres/MySQL/Redis via Compose/DDEV/Testcontainers | Every non-trivial query, transaction, or external contract |
| **End-to-end (E2E)** | Critical user journeys in a real browser (Playwright) | Running app stack | Smoke paths only: login, core workflow, checkout/submit, permissions |

Do not mock the database when testing SQL/ORM queries—use an isolated test database or container.

## Designing a QA pass for a feature or release

1. **Map requirements to cases:** list happy path, empty/boundary inputs, invalid inputs, permission boundaries (cross-user / cross-tenant), retry/idempotency, and failure modes.
2. **Write the regression test first for bugs:** confirm the test fails on the bug, apply the fix, confirm it passes.
3. **Keep fixtures minimal and explicit:** create only the data each test needs; avoid giant shared seed files that break unrelated tests.
4. **Isolate state:** each test owns its data (unique IDs, transaction rollback, or truncated tables) so tests can run in parallel and in any order.

## E2E & anti-flakiness rules (Playwright and browser tests)

- Locate elements by accessible role, label, or `data-testid` (`getByRole`, `getByLabel`, `getByTestId`)—never brittle CSS/XPath chains.
- Never use fixed `sleep` / `waitForTimeout`; wait on web-first assertions (`expect(locator).toBeVisible()`) or specific network responses.
- Keep E2E focused on critical journeys; push combinatorics (validation errors, edge math) down to unit and API tests.
- Capture traces/screenshots/video on first retry in CI so failures are diagnosable without re-running locally.

## Verification & reporting

Before calling QA complete, report:
- Exact commands executed and pass/fail counts per layer.
- Any skipped layers or environments not tested locally.
- Gaps that still need manual verification (e.g., third-party webhooks, mobile Safari, email rendering).

## Skillset learning

When a bug escapes QA, record why existing tests missed it and add the missing category (e.g., cross-tenant authz check, timezone boundary, migration rollback) to the project's test suite—and if it applies across repos, propose adding the pattern here via `kit-improve`.
