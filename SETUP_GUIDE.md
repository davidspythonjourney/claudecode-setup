# Setup guide — Claude Code ship kit

How to instantiate this skeleton on a new or existing project. Quality comes from
skills, hooks, and permissions — not from loading research notes.

## Layout

1. **Global (optional):** `~/.claude/CLAUDE.md` — machine-wide habits (surgical reads, investigate-before-answer).
2. **Project (this kit):** `./CLAUDE.md` — lean pointer; stack filled by intake.
3. **Path-scoped rules:** `.claude/rules/*.md` only when matching dirs exist. Templates: `docs/templates/rules/`.
4. **Intake first:** skill `intake-project` before inventing architecture.

## Install into a project

```bash
# Example: merge ship kit into current directory
rsync -a \
  --exclude '.git' \
  --exclude '.venv' \
  --exclude '.env' \
  --exclude '.claude/settings.local.json' \
  /path/to/claudecode-setup/ ./
```

Committed `.claude/settings.json` already includes:

- Portable permissions (deny / ask / allow)
- SessionStart: re-seed pointers after compact / resume / clear
- PreToolUse Bash guard
- PostToolUse format-on-edit
- Stop: run detected tests (blocks Stop on failure) + dirty-git reminder

Optional machine overrides only — gitignored `.claude/settings.local.json`.

## Verify

```bash
claude
```

- Edit a file; confirm format hook runs when a formatter is installed.
- Stop a session after changing tested code; confirm tests run on Stop when a suite exists.

## Workflows

### 0. Intake (new product)
1. Describe the product briefly.
2. Ask: "Run project intake."
3. Confirm the summary before files are written.

### 1. Planning
For changes touching 3+ files or architecture: ask to plan → approve before edits.

### 2. Implementation
- Prefer `tdd-cycle` when you ask for test-first / core logic.
- Format runs on edit; lint/typecheck scripts exist but are optional (wire in `settings.json` if you want them every edit).
- Stop runs detected pytest/npm tests.

### 3. Review
Ask: "Review code changes." Skill `review-code` triages scope, then spawns
`agents/code-reviewer.md` for the audit. The parent does not duplicate the
audit when the subagent succeeds; if Agent spawn fails, the parent reviews
inline with the same report schema and notes the fallback.

### 4. New skills / hooks
- Skill: ask to author with `write-prompt` → file under `.claude/skills/<name>/SKILL.md`.
- Hook: ask `write-hook` → script under `.claude/hooks/` + wire in `.claude/settings.json`.
- After intake chooses Python: agent locks `uv` / `ruff` / `pytest` into `CLAUDE.md` + `CONVENTIONS.md`.

## Diagnostics
- Context drift: `/compact` or `/context`; SessionStart re-seed hook fires on compact/resume/clear — still open `@CLAUDE.md` / `@ARCHITECTURE.md` if needed.
- Bash blocked: check PreToolUse `pretooluse-bash-guard.py` and deny rules in `.claude/settings.json`.
- Test Stop blocked: fix failing tests or temporarily adjust the Stop hook for that session if intentional.
- Hooks menu: `/hooks` in Claude Code (read-only list).
