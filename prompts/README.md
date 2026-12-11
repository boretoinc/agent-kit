# Prompts

Reusable prompts, versioned so you can tell whether an edit made them better.

One file per prompt: `prompts/<name>.md`.

```markdown
---
name: <name>
version: 1
use_for: <when to use it>
inputs: [<placeholder>, ...]
---

<prompt text with {{placeholders}}>

## Changelog
- v1: initial version.
```

To improve a prompt, keep one or two real sample inputs in `prompts/samples/<name>/`, run the old and new versions on them, and bump `version` only if the new output is better. Note what changed and why in the changelog.

A prompt you run repeatedly as a multi-step task should become a skill instead.
