@../AGENTS.md

# Claude Code specifics

- Before reporting a non-trivial code change as done, delegate a review to the `code-reviewer` subagent and address what it finds.
- For changes to Dockerfiles, Compose, CI workflows, Terraform, DDEV, or Colima configuration, delegate to the `infra-reviewer` subagent before applying anything.
- For auth, sessions, uploads, user input, outbound HTTP, payments, secrets, dependency upgrades, or new services, delegate to the `appsec-reviewer` subagent.
- A PreToolUse hook blocks shell commands that read secret files, dump credentials, or create long-lived cloud keys. If it blocks something legitimate, tell the user and stop; do not rephrase the command to get around it.
- Permissions, hooks, and subagents come from this kit's `claude/` directory (linked into `~/.claude/`). Propose changes with the `kit-improve` skill instead of editing `~/.claude/settings.json` directly.
