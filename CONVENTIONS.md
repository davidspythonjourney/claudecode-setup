# Code Conventions & Style Guide

Imported on demand by CLAUDE.md.

> **Status:** Unfilled. Fill via `intake-project` once the stack is chosen.

## Mechanical defaults (skeleton)
- **Format on edit:** `.claude/hooks/post-edit-format.sh` (advisory if formatters missing).
- **Tests on stop:** `.claude/hooks/pre-commit-tests.sh` runs detected pytest/npm suites and blocks Stop on failure.
- **Package managers:** Prefer the project's standard tool; ask before adding/removing deps when permissions require it.
- **After intake (Python kit default):** lock `uv` + `ruff` + `pytest` here and in `CLAUDE.md` — replace placeholders with real commands.
- **New hooks:** skill `write-hook` (script + wire in `.claude/settings.json`).

## Style & Formatting
*Pending intake.*

## Error Handling
*Pending intake.*

## Comments
- Prefer self-documenting names.
- Comment only non-obvious rationale.
