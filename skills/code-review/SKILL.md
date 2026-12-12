---
name: code-review
description: Perform an independent, severity-ranked code review of a git diff, pull request, or feature branch for correctness, edge cases, maintainability, performance, and test coverage. Use before merging, when asked to review changes, or as a separate reviewer pass after implementing a feature.
---

# Agentic code review

Review as an independent engineer, not the author who wrote the change. If you just implemented the code, treat the diff skeptically and re-verify every assumption from scratch.

## Inputs to gather first

1. The diff (`git diff main...HEAD` or staged/working diff), plus commit messages or PR description.
2. Surrounding code: callers, interfaces, types, migrations, and related tests—not just the changed lines.
3. Deterministic checks: run the repo's linter, type checker, and test suite (or inspect CI output) before commenting on style or syntax.

## Review pass (in order)

1. **Correctness & invariants:** off-by-one errors, null/undefined handling, error paths, partial failures, concurrency/races, idempotency, timezone/encoding assumptions.
2. **Data & boundaries:** schema migrations (reversible? lock-safe?), backwards compatibility of APIs/events, input validation, pagination/unbounded queries.
3. **Security handoff:** flag any authn/authz, secret, injection, SSRF, or trust-boundary changes and run the `appsec-review` skill on them.
4. **Tests & observability:** do tests cover failure and boundary cases (not just the happy path)? Are errors logged with enough context and without leaking PII/secrets?
5. **Simplicity & scope:** dead code, unnecessary abstractions, unrelated refactors mixed into the diff.

## Output format

Group findings by severity. Every finding **must** cite `file:line`, explain the concrete failure scenario, and propose a minimal fix:

- **Blocker:** bug, data loss, security flaw, broken contract, or missing critical test. Must fix before merge.
- **Major:** edge case, performance bottleneck, fragile design, or poor error handling likely to hurt soon.
- **Minor:** readability, clarity, or small simplification.
- **Nit:** optional preference; prefix with `nit:`.

End with:
- **Verification run:** exact commands run and results (or what could not be run).
- **Verdict:** `Approve`, `Approve with minor notes`, or `Request changes`.

## Skillset learning

When a review catches a recurring bug class—or misses one that escapes to QA/prod—promote the lesson via `kit-improve`:
- If a linter or Semgrep rule can catch it, add the rule there instead of bloating this skill.
- Add an anonymized minimal diff to `prompts/samples/code-review/` so future edits to `prompts/code-review.md` are regression-tested against real bugs.
