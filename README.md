# agent-kit

One source of truth for coding-agent instructions, skills, templates, and prompts, linked into Cursor, Claude Code, Codex, and GitHub Copilot.

## Layout

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global working agreement loaded by every agent |
| `skills/<name>/SKILL.md` | Task procedures in the Agent Skills format, with `scripts/` and `templates/` |
| `prompts/` | Versioned reusable prompts |
| `scripts/sync` | Links the kit into each agent's global config |

## Install

```bash
scripts/sync           # create or repair links
scripts/sync status    # check links
scripts/sync unlink    # remove them
```

| Agent | Instructions | Skills |
| --- | --- | --- |
| Cursor | Paste `AGENTS.md` into Settings > Rules > User Rules | `~/.agents/skills` |
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills` |
| GitHub Copilot CLI | `~/.copilot/copilot-instructions.md` | `~/.agents/skills` |

Cursor also reads `~/.claude/skills`. Both locations link to the same folders.

Links are symlinks, so edits in this repo take effect in every agent's next session. Existing files that would be replaced are kept as `<name>.bak-<timestamp>`.

## Improving the kit

Agents propose additions through the `kit-improve` skill; you review and commit. Keep `AGENTS.md` short and move procedures into skills.

## Planned

- OpenViking (local Docker) as shared search and memory across agents, with this kit imported as resources and skills.
- More skills: Terraform, Node/npm project setup, PHP/Composer.
