# agent-kit

One source of truth for coding-agent instructions, skills, templates, and prompts, linked into Cursor, Claude Code, Codex, and GitHub Copilot.

## Layout

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global working agreement loaded by every agent |
| `skills/<name>/SKILL.md` | Task procedures in the Agent Skills format, with `scripts/` and `templates/` |
| `claude/` | Claude Code only: `CLAUDE.md` (imports `AGENTS.md`), `settings.json` (permissions and hooks), `hooks/`, `agents/` (subagents) |
| `prompts/` | Versioned reusable prompts (with regression samples under `prompts/samples/`) |
| `scripts/sync` | Links the kit into each agent's global config |

### Skills

| Skill | Use for |
| --- | --- |
| `cloud-auth` | AWS SSO / gcloud login, identity checks, ECR & Artifact Registry |
| `colima` | Docker daemon on macOS via Colima; Compose/Buildx plugins |
| `ddev` | PHP/CMS local environments (Drupal, WordPress, Laravel, …) |
| `docker-compose` | Dockerfiles, Compose files, health checks, `.dockerignore` |
| `databases` | Postgres & MySQL/MariaDB setup, migrations, dumps/restores |
| `ci-cd` | GitHub Actions, OIDC deploys, least-privilege workflows |
| `code-review` | Independent severity-ranked diff review |
| `qa-testing` | Unit → API → integration → Playwright E2E pyramid |
| `appsec-review` | Threat model, OWASP/ASVS, SAST/SCA triage |
| `pentest-workflow` | Authorized/local PoC verification only |
| `compliance-readiness` | SOC 2 / ISO / GDPR control & evidence checks |
| `kit-improve` | Promote reusable lessons back into the kit |

Claude Code subagents: `code-reviewer` (code changes, read-only), `infra-reviewer` (Docker, CI, Terraform, DDEV, databases), and `appsec-reviewer` (auth, input, secrets, supply chain).

## Install

```bash
scripts/sync           # create or repair links
scripts/sync status    # check links
scripts/sync unlink    # remove them
```

| Agent | Instructions | Skills |
| --- | --- | --- |
| Cursor | Paste `AGENTS.md` into Settings > Rules > User Rules | `~/.agents/skills` |
| Claude Code | `~/.claude/CLAUDE.md`, plus `settings.json`, `hooks/`, and `agents/` | `~/.claude/skills` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills` |
| GitHub Copilot CLI | `~/.copilot/copilot-instructions.md` | `~/.agents/skills` |

Cursor also reads `~/.claude/skills`. Both locations link to the same folders.

Links are symlinks, so edits in this repo take effect in every agent's next session. Existing files that would be replaced are kept as `<name>.bak-<timestamp>`.

Claude Code can rewrite `~/.claude/settings.json` when you change settings in its UI, which may replace the link with a plain file. If `scripts/sync status` reports `differs` for it, copy the changes you want into `claude/settings.json` and run `scripts/sync` again.

The `guard-secrets` hook blocks shell commands that read secret files, print secret variables, or create long-lived cloud keys. It catches mistakes; it is not a sandbox.

## Improving the kit

Agents propose additions through the `kit-improve` skill; you review and commit. Keep `AGENTS.md` short and move procedures into skills. When a reviewer or QA/security pass finds a recurring issue, promote it to a scanner rule, a test pattern, or a skill checklist—and keep anonymized diffs under `prompts/samples/` so prompt edits can be regression-tested.

## Planned

- OpenViking (local Docker) as shared search and memory across agents, with this kit imported as resources and skills.
- More skills: Terraform, Node/npm project setup, PHP/Composer.
- More regression samples under `prompts/samples/` for reviewer prompt tuning.
- The same secrets guard for Cursor, Codex, and Copilot hooks.
