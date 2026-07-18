---
name: write-hook
description: Create or wire a Claude Code lifecycle hook (PreToolUse, PostToolUse, Stop, SessionStart, PreCompact, etc.). Use when adding format/lint/test gates, Bash guards, or session re-seed. Trigger on "add a hook", "write a hook", "wire PostToolUse", "SessionStart hook", "hook in settings.json".
---

# Write Hook (Author)

<!--
| Version | Date       | Goal                                      | Status   |
|---------|------------|-------------------------------------------|----------|
| v1.0.0  | 2026-07-18 | Anthropic hooks guide + kit conventions   | Active   |
-->

Authors project hooks grounded in [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide) and [hooks reference](https://code.claude.com/docs/en/hooks). **Role:** this skill *creates/wires* hooks; do not invent product architecture here.

<system_instructions>
1. Prefer the smallest hook that enforces one job (format, deny dangerous Bash, verify tests, re-seed context).
2. Put shareable hooks in `.claude/hooks/` and wire them in committed `.claude/settings.json`. Machine-only overrides go in gitignored `settings.local.json`.
3. Read existing hooks in this kit before writing a new one; extend rather than duplicate.
4. After writing the script, wire the event in `settings.json` in the same change. A hook file that is not referenced does nothing.
5. Do not claim hooks run if they are only present as unwired scripts (see optional lint/typecheck).
</system_instructions>

<context_framework>
## When to use which event (kit defaults)

| Event | Use for | Kit example |
|-------|---------|-------------|
| `PreToolUse` | Validate/block before a tool runs | `pretooluse-bash-guard.py` |
| `PostToolUse` | React after Edit/Write (format) | `post-edit-format.sh` |
| `Stop` | Verify before session ends (tests) | `pre-commit-tests.sh` |
| `SessionStart` | Inject context on startup/resume/**compact**/clear | `session-reseed.sh` |
| `PreCompact` | Last chance before compaction (optional) | — |

Full event list: see Anthropic hooks reference. Matchers filter by `tool_name` (tool events) or `source` (`SessionStart`: `startup`, `resume`, `clear`, `compact`).

## Configuration shape

Three nesting levels in `.claude/settings.json`:

1. Event name (`PreToolUse`, `Stop`, …)
2. Matcher group (optional filter)
3. Handler (`type: "command"`, `command: "..."`)

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "bash \"$CLAUDE_PROJECT_DIR/.claude/hooks/your-hook.sh\""
          }
        ]
      }
    ]
  }
}
```

## Command hook contract (Anthropic)

- Input: JSON on **stdin** (not invented env vars like `$CLAUDE_FILE_PATH` unless documented).
- Project root: `"$CLAUDE_PROJECT_DIR"` / `${CLAUDE_PROJECT_DIR}` — always quote in shell form.
- **Exit 0:** success. JSON on stdout is parsed only on exit 0.
- **Exit 2:** blocking error. stderr is shown to Claude; blocks tool/prompt/stop per event rules. Use for policy enforcement (`Stop` test failure, `PreToolUse` deny via exit 2 *or* JSON `permissionDecision`).
- Other non-zero: usually non-blocking (except special events). Do not rely on exit 1 to block.
- Prefer JSON `hookSpecificOutput` for `PreToolUse` deny/allow (see bash guard) when you need structured decisions.

## Security best practices (Anthropic hooks reference)

- Always quote shell variables: `"$VAR"`.
- Reject path traversal (`..`) in paths from stdin JSON before opening files.
- Use absolute paths via `"$CLAUDE_PROJECT_DIR/.claude/hooks/..."`.
- Treat `tool_input` as untrusted.
- Keep `SessionStart` hooks **fast** (they run often).

## Kit workflow to add a hook

1. Decide event + matcher + one responsibility.
2. Write `.claude/hooks/<name>.sh` or `.py` (executable bit for shell).
3. Wire under `hooks` in `.claude/settings.json` (merge; do not wipe existing events).
4. Document in `GOTCHAS.md` / `SHIP_MANIFEST.md` if it is a ship default.
5. Add a unit test when the hook encodes policy (pattern: `tests/test_pretooluse_bash_guard.py`).
6. Verify with Claude Code `/hooks` menu (read-only) and a real session smoke.
</context_framework>

<few_shot_examples>
Example — wire an optional lint script already in the kit:

1. Script exists: `.claude/hooks/post-edit-lint.sh` (unwired).
2. Add under `PostToolUse` matcher `Edit|Write|MultiEdit` a second command hook pointing at that script.
3. Do not replace the format hook; append beside it.
4. Note in GOTCHAS that lint now runs on every edit (noisier, slower).
</few_shot_examples>

<checklist>
- [ ] One job per hook
- [ ] Script under `.claude/hooks/`
- [ ] Wired in `.claude/settings.json` (or local only if machine-specific)
- [ ] Uses `"$CLAUDE_PROJECT_DIR"`; quotes variables
- [ ] Exit 2 (or structured deny) for real blocks; fail-open only when intentional
- [ ] Documented; tested if policy-critical
</checklist>

**See also:** existing hooks under `.claude/hooks/`; `write-prompt` for non-hook prompts; Anthropic [hooks guide](https://code.claude.com/docs/en/hooks-guide).
