# Gotchas & System Pitfalls

Known quirks and environmental edge cases. Imported on demand by CLAUDE.md.

## 1. Project-specific pitfalls
*None yet. Add real traps via `intake-project` or when you hit them.*

## 2. Claude Code tool quirks (ship defaults)
- **Surgical reads:** Prefer `offset`/`limit` for files over ~150 lines. Broad reads poison context.
- **Minimum context per agent:** Subagents return structured summaries, not raw dumps (`delegate-research`).
- **JSON Write trap:** Writing content that looks like raw JSON with the Write tool can fail validation. Prefer a Bash heredoc for JSON files when that happens.
- **Auto-compaction drift:** After compaction, re-seed with `@CLAUDE.md` / `@ARCHITECTURE.md` / `@.claude/PROJECT_STATE.md`.
- **Permissions:** Portable deny/ask live in `.claude/settings.json`. Machine-only overrides belong in gitignored `settings.local.json`.
- **Bash guard:** PreToolUse `.claude/hooks/pretooluse-bash-guard.py` denies high-risk Bash patterns even if a local allow rule is loose.
- **Optional lint/typecheck scripts:** Present under `.claude/hooks/` but not wired on every edit — run manually or wire per project if needed.
