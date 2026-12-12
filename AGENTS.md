# Global working agreement

Applies to every project and every coding agent (Cursor, Claude Code, Codex, Copilot).
A project's own `AGENTS.md` overrides this file where the two disagree.

Source of truth: `~/code/agent-kit`. Edit it there, never in a linked copy.

## How to work

- Read the project's `AGENTS.md`, README, and build files before changing code. Match the existing style, naming, and tooling.
- Before a multi-step task, check whether a skill covers it (cloud login, Colima, DDEV, Docker/Compose, databases, CI/CD, QA, code review, appsec, authorized pentest, compliance). Follow the skill rather than improvising.
- For non-trivial changes, run an independent `code-review` pass (fresh context, not the authoring chat). Route auth, secrets, injections, and trust-boundary changes through `appsec-review`.
- Make the smallest change that solves the problem. Do not refactor, rename, or reformat unrelated code.
- Ask before adding a production dependency, changing a public API, running a database migration, or touching infrastructure.

## Verify before claiming done

- Run the project's own lint, type check, and tests for what you changed. Prefer the `qa-testing` pyramid: unit → API/functional → integration (real DB) → critical-path E2E only. Report what you ran and what failed.
- If something cannot be verified locally (a cloud deploy, a CI run), say so explicitly instead of implying success.
- For infrastructure, show the plan or diff (`terraform plan`, `docker compose config`, `gcloud ... --dry-run` where available) before applying.
- Never run active security probes against production or unauthorized hosts; use `pentest-workflow` only on local or explicitly approved staging targets.

## Git

- Never commit to `main` or push unless asked. Never force-push a shared branch.
- One logical change per commit, with a message that says why.
- Never commit `.env` files, credentials, keys, kubeconfigs, or Terraform state.

## Secrets and cloud access

- Never print, log, paste, or store secrets, tokens, or keys, including in memory tools or knowledge bases.
- Use short-lived credentials: AWS IAM Identity Center (SSO) locally, OIDC from CI. No long-lived access keys.
- Before any cloud command that changes something, confirm the active account, project, and region (see the `cloud-auth` skill).

## Defaults when the project has no preference

- Containers: `compose.yaml` with Docker Compose v2, multi-stage builds, non-root user, pinned base image tags. Docker runs on Colima on this Mac, not Docker Desktop.
- Local PHP and CMS sites (Drupal, WordPress, Laravel): DDEV. Run PHP tools through it (`ddev composer`, `ddev drush`, `ddev wp`).
- Databases: the major version production uses, pinned; never an end-of-life version for new work. Snapshot or dump before any import, migration, or version change.
- CI: GitHub Actions with least-privilege `permissions:` and OIDC to the cloud.
- Node: the package manager already in use (look for the lockfile); otherwise pnpm. Pin the Node version in `.nvmrc` or `package.json` `engines`.
- PHP: Composer with a committed `composer.lock` and the `platform` PHP version set.

## Keep what you learn

When you solve something reusable (a working deploy recipe, a fix for a recurring tooling error, a better prompt), propose adding it to the kit with the `kit-improve` skill. Do not edit the kit silently.
