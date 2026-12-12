---
name: kit-improve
description: Propose an update to the shared agent-kit (global AGENTS.md, skills, templates, prompts) when a session produced something reusable across projects, such as a working deploy recipe, a fix for a recurring tooling error, a corrected convention, or a better prompt. Use when the user says "remember this for next time", "add this to the kit", or "make this a skill", or at the end of a task that solved a problem likely to recur.
---

# Improve the agent kit

The kit at `~/code/agent-kit` is the shared source of truth for every coding agent. Changes there affect all projects, so they are proposed and reviewed, never applied silently.

## Decide whether it belongs

Promote it only if all of these hold:

- It applies beyond the current project, or to a whole category of projects (all Laravel apps, all Cloud Run services).
- It was verified in this session: the command ran, the build passed, the deploy worked.
- It contains no secrets, account IDs, internal hostnames, or customer data. Replace those with placeholders like `<project-id>`.

Project-specific knowledge goes in that project's `AGENTS.md` or docs instead.

## Choose where it goes

| Kind of learning | Destination |
| --- | --- |
| Rule every agent must always follow | `AGENTS.md` (keep it short; every line costs context in every session) |
| Step-by-step procedure for a task | A skill: update an existing one, or create `skills/<name>/SKILL.md` |
| Reusable file (workflow, Dockerfile, config) | `skills/<skill>/templates/` |
| Reusable prompt | `prompts/` (see `prompts/README.md`) |
| A pitfall with a known fix | The "Common failures" section of the relevant skill |

Prefer extending an existing skill to creating a new one. A new skill needs a folder name matching its `name:` (lowercase, hyphens) and a `description` that says what it does and when to use it, because agents pick skills from the description alone.

## Make the change

1. Show the user the proposed diff and the reason before editing.
2. Edit files under `~/code/agent-kit` (never through the linked copies in `~/.agents`, `~/.claude`, and so on).
3. Run `scripts/sync` from the kit root if you added or removed a skill (links `~/.agents/skills`, `~/.cursor/skills`, and `~/.claude/skills`).
4. If `AGENTS.md` changed, remind the user to paste it into User Rules via ⌘⇧P → Cursor Settings → Rules (see `USER_RULES.md`).
5. Commit only if the user asks, with a message describing what was learned and where it came from.
