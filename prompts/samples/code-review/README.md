# Code-review regression samples

Store anonymized, minimal diffs that previously contained real bugs or review misses.

Layout:

```text
prompts/samples/code-review/
  <case-id>/
    input.diff          # the change under review
    expected.md         # findings a good review must surface (severity + theme)
    notes.md            # optional: what escaped and how it was caught later
```

When editing `prompts/code-review.md` or the `code-review` skill, run the prompt against each sample and confirm expected findings still appear without a large rise in false positives.
