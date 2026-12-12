# Grok Build User Rules

User Rules are account-level, always-on Agent instructions. They sync with your Grok Build login across devices. They are **not** a file under `~/.cursor/`.

“Customize → Rules” in the docs is **not** a top menubar. Use one of these paths:

## Open User Rules

**IDE (most reliable):**
1. **⌘⇧P** (macOS) or **Ctrl+Shift+P** (Windows/Linux)
2. Run **Cursor Settings** (command name may still say Cursor in Grok Build)
3. Left sidebar → **Rules** → **User Rules**

Do not use **⌘,** / **Ctrl+,** — that opens VS Code editor settings, not User Rules.

**Agents Window:**
1. Open the Agents Window (agent UI)
2. Sidebar → **Customize**
3. Filter → **Rules**, scope → **User**

## Keep them aligned with this kit

Whenever `AGENTS.md` changes, paste its full contents into User Rules (replace the previous paste). Keep User Rules identical to `AGENTS.md` so Grok Build and the file-based agents (Codex, Claude via `CLAUDE.md`, Copilot) share one working agreement.

Do not put long procedures here—those belong in skills.
