# Claude Code ship kit

Portable Claude Code starting point: skills, hooks, permissions, lean `CLAUDE.md`, and intake stubs.

**Goal:** clone (or copy) into any project, describe the product, run intake — stack-agnostic, no proxy baggage.

## Quick setup into an existing project

```bash
# From the project root you want to instrument:
git clone git@github.com:davidspythonjourney/claudecode-setup.git /tmp/claude-ship-kit
rsync -a \
  --exclude '.git' \
  --exclude '.venv' \
  --exclude '.env' \
  --exclude '.claude/settings.local.json' \
  /tmp/claude-ship-kit/ ./
```

Or treat this repo as a template and clone fresh, then run intake.

## After copy

1. Open Claude Code in the project: `claude`
2. Ask: **Run project intake** (skill `intake-project`)
3. Answer question batches; confirm before files are written
4. Use `plan-feature` → implement → `review-code` (spawns `code-reviewer`) / `tdd-cycle` as needed

Machine-only overrides (extra Bash allows, `defaultMode`) go in gitignored `.claude/settings.local.json` — never commit them.

## What ships

- `CLAUDE.md` — lean always-on pointer
- `ARCHITECTURE.md` / `CONVENTIONS.md` — stubs until intake
- `GOTCHAS.md` — Claude Code quirks + room for project pitfalls
- `.claude/settings.json` — portable deny/ask/allow + hooks
- `.claude/hooks/` — bash guard, format-on-edit, verify-on-stop (+ optional lint/typecheck scripts, unwired)
- `.claude/skills/` — intake, plan, review (orchestrator), TDD, write/audit prompt, write-hook, delegate-research
- `.claude/agents/code-reviewer.md` — review worker spawned by `review-code`
- `.claude/memory/decisions.md` — empty seed log
- `docs/templates/rules/` — copy into `.claude/rules/` only when those paths exist
- `utils/generate_map.py` — optional repo map refresh

See [`SHIP_MANIFEST.md`](SHIP_MANIFEST.md) and [`SETUP_GUIDE.md`](SETUP_GUIDE.md).

## Verify skeleton helpers (optional)

```bash
uv sync --group dev
uv run pytest -q
```
