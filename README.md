# agent-kit

One source of truth for coding-agent instructions, skills, templates, and prompts, linked into Grok Build (Cursor), Claude Code, Codex, and GitHub Copilot on every development machine.

Portability is **account layer + git layer**, not arch/binaries:

| Layer | What | How it follows you |
| --- | --- | --- |
| Account | Always-on User Rules | Paste `AGENTS.md` into User Rules (⌘⇧P → Cursor Settings → Rules; syncs with your login). See `USER_RULES.md` |
| Git | Skills, Claude settings/hooks/subagents, prompts, templates | Clone this repo on each Mac/Linux machine and run `scripts/sync` |
| Cloud Agents (optional) | Same personal skills on hosted agents | Enable **Sync Skills for Cloud Agents** after `scripts/sync` has linked `~/.cursor/skills/` |

## New machine (Mac or Linux)

```bash
git clone git@github.com:gfalster/agent-kit.git ~/code/agent-kit
cd ~/code/agent-kit
scripts/sync
scripts/sync status    # every line should be "ok"
```

Then once per Grok Build account (not per machine, if User Rules already match):

1. Paste `AGENTS.md` into **User Rules** — ⌘⇧P → **Cursor Settings** → **Rules** (see `USER_RULES.md`; “Customize” is an Agents Window sidebar panel, not a top menu).
2. If you use Cloud Agents: enable **Sync Skills for Cloud Agents** (Agents → Context and Tools, or Skills in Customize).

Clone path can be anywhere; `scripts/sync` resolves the kit from its own location. Prefer the same path on each machine only for muscle memory.

## Layout

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global working agreement (also the User Rules paste source) |
| `USER_RULES.md` | How to keep account User Rules in sync with `AGENTS.md` |
| `skills/<name>/SKILL.md` | Task procedures (Agent Skills format) plus optional `scripts/` and `templates/` |
| `claude/` | Claude Code: `CLAUDE.md` (imports `../AGENTS.md`), `settings.json`, `hooks/`, `agents/` |
| `prompts/` | Versioned reusable prompts (`prompts/samples/` for reviewer regressions) |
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

Claude Code subagents: `code-reviewer`, `infra-reviewer`, and `appsec-reviewer`.

## Install / repair links

```bash
scripts/sync           # create or repair links
scripts/sync status    # check links
scripts/sync unlink    # remove kit links only
```

| Agent | Instructions | Skills |
| --- | --- | --- |
| Grok Build / Cursor (local) | Account **User Rules** (paste `AGENTS.md`) | `~/.agents/skills` and `~/.cursor/skills` |
| Grok Build Cloud Agents | Same User Rules | `~/.cursor/skills` via **Sync Skills for Cloud Agents** |
| Claude Code | `~/.claude/CLAUDE.md` + settings, hooks, agents | `~/.claude/skills` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills` |
| GitHub Copilot CLI | `~/.copilot/copilot-instructions.md` | `~/.agents/skills` |

All skill roots are symlinks to the same folders in this repo. Grok Build may list a skill more than once if it scans several roots; the content is identical.

Links are symlinks, so edits in this repo apply on the next agent session. Existing non-kit files that would be replaced are kept as `<name>.bak-<timestamp>`.

Claude Code can rewrite `~/.claude/settings.json` from its UI and break the symlink. If `scripts/sync status` reports `differs`, merge changes into `claude/settings.json` here and run `scripts/sync` again.

The `guard-secrets` hook blocks shell commands that read secret files, print secret variables, or create long-lived cloud keys. It catches mistakes; it is not a sandbox.

## Improving the kit

Agents propose additions through the `kit-improve` skill; you review and commit. Keep `AGENTS.md` short and move procedures into skills. After changing `AGENTS.md`, update account User Rules on any device that uses Grok Build.

## Planned

- OpenViking (local Docker) as shared search and memory across agents, with this kit imported as resources and skills.
- More skills: Terraform, Node/npm project setup, PHP/Composer.
- More regression samples under `prompts/samples/` for reviewer prompt tuning.
- The same secrets guard for Grok Build, Codex, and Copilot hooks.
