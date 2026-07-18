# Gotchas & System Pitfalls

Known quirks and environmental edge cases. Imported on demand by CLAUDE.md.

## 1. Project-specific pitfalls
*None yet. Add real traps via `intake-project` or when you hit them.*

## 2. Claude Code tool quirks (ship defaults)
- **Surgical reads:** Prefer `offset`/`limit` for files over ~150 lines. Broad reads poison context.
- **Minimum context per agent:** Subagents return structured summaries, not raw dumps (`delegate-research`).
- **JSON Write trap:** Writing content that looks like raw JSON with the Write tool can fail validation. Prefer a Bash heredoc for JSON files when that happens.
- **Auto-compaction drift:** SessionStart hook `session-reseed.sh` injects re-seed pointers after `compact` / `resume` / `clear`. Still prefer reading `@CLAUDE.md` / `@ARCHITECTURE.md` / `@.claude/PROJECT_STATE.md` when starting non-trivial work.
- **Permissions:** Portable deny/ask live in `.claude/settings.json`. Machine-only overrides belong in gitignored `settings.local.json`.
- **Bash guard:** PreToolUse `.claude/hooks/pretooluse-bash-guard.py` denies high-risk Bash patterns even if a local allow rule is loose.
- **Bash guard fail-open:** On malformed stdin the guard exits 0 (allow) so a broken hook never bricks the session. Permissions deny/ask in `settings.json` remain the primary gate.
- **Review routing:** Always go through skill `review-code`. It spawns `code-reviewer`; do not invoke the agent alone unless debugging. If Agent spawn fails, the parent reviews inline with the same schema.
- **Optional lint/typecheck scripts:** Present under `.claude/hooks/` but not wired on every edit — use skill `write-hook` to wire them in `settings.json` when wanted.
- **Adding hooks:** Skill `write-hook` — script in `.claude/hooks/` + wire event in `.claude/settings.json`. See Anthropic [hooks guide](https://code.claude.com/docs/en/hooks-guide).
