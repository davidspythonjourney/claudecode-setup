# Project Standards (Claude Code Skeleton)

Portable starting point for any project. Stack, architecture, and conventions are
filled per project via the `intake-project` skill — do not invent them here.

## How to use
1. Describe the product (or paste existing context).
2. Ask for **project intake** → fills `ARCHITECTURE.md`, `CONVENTIONS.md`, `PROJECT_STATE.md`, decisions.
3. Plan non-trivial work with `plan-feature`; implement; review with `review-code` when it matters.
4. New skill → `write-prompt`. New hook → `write-hook` (must wire in `.claude/settings.json`).

## Core commands (lock concrete values via intake — do not leave vague)
- **Tests:** `uv run pytest` (Python) or project `npm test` — intake must lock one
- **Format on edit:** PostToolUse `post-edit-format.sh` (ruff/prettier if installed)
- **Verify on stop:** `pre-commit-tests.sh` runs detected suites; blocks Stop on failure
- **After compact:** SessionStart `session-reseed.sh` injects `@CLAUDE.md` / `@ARCHITECTURE.md` / `@.claude/PROJECT_STATE.md` pointers

## Context hygiene
- Prefer surgical reads (`offset`/`limit`); broad exploration via `delegate-research`.
- Project truth: `@ARCHITECTURE.md`, `@CONVENTIONS.md`, `@GOTCHAS.md`, `@.claude/PROJECT_STATE.md`.
- Decisions: `@.claude/memory/decisions.md`.
- Path-scoped rules only under `.claude/rules/` when those paths exist; templates in `docs/templates/rules/`.
- Prefer the smallest change. Reject over-engineering unless asked.

## Pointers
- **Architecture:** @ARCHITECTURE.md
- **Conventions:** @CONVENTIONS.md
- **Gotchas:** @GOTCHAS.md
- **Repo map:** @.claude/map.md
