# Ship manifest — what clones with the kit

Copy/rsync everything **except** `.git/`, `.venv/`, `.env`, `.claude/settings.local.json`.

## Root (always-on docs)

| File | Role | Per-project? |
|------|------|----------------|
| `CLAUDE.md` | Lean always-on pointer | Update stack/commands after intake |
| `ARCHITECTURE.md` | System design stub | Fill via intake |
| `CONVENTIONS.md` | Style stub + mechanical defaults | Fill via intake |
| `GOTCHAS.md` | Claude quirks + project pitfalls | Extend via intake |
| `README.md` | How to install the kit | Optional in product repos |
| `SETUP_GUIDE.md` | Human setup + workflows | Optional in product repos |
| `SHIP_MANIFEST.md` | This file | Optional in product repos |
| `.gitignore` | Secrets + local settings | Keep / merge |
| `pyproject.toml` | Minimal deps for utils tests | Replace with product pyproject when you have one |

## `.claude/` (behavior)

| Path | Role |
|------|------|
| `settings.json` | Portable permissions + SessionStart re-seed / PreToolUse / format PostToolUse / Stop tests |
| `hooks/session-reseed.sh` | Re-seed pointers on compact/resume/clear (wired) |
| `hooks/pretooluse-bash-guard.py` | Deny dangerous Bash |
| `hooks/post-edit-format.sh` | Format on edit (wired) |
| `hooks/post-edit-lint.sh` | Optional — **not wired** |
| `hooks/post-edit-typecheck.sh` | Optional — **not wired** |
| `hooks/pre-commit-tests.sh` | Verify-on-stop (wired) |
| `hooks/on-stop-remind.sh` | Dirty-git reminder (wired) |
| `skills/*/SKILL.md` | intake, plan, review, tdd, write/audit prompt, write-hook, delegate-research |
| `agents/code-reviewer.md` | Review worker spawned by `review-code` |
| `memory/decisions.md` | Empty decision log |
| `PROJECT_STATE.md` | Phase / tasks stub |
| `map.md` | Regenerable file tree (`utils/generate_map.py`) |
| `rules/` | Empty until you copy templates |
| `settings.local.json` | **Do not ship** — machine-only, gitignored |

## Templates & helpers

| Path | Role |
|------|------|
| `docs/templates/rules/*` | Copy into `.claude/rules/` when paths exist |
| `utils/generate_map.py` | Optional map refresh |
| `tests/*` | Tests for utils + bash guard |

## Not shipped

| Path | Why |
|------|------|
| `.env` | Secrets |
| `.claude/settings.local.json` | Machine overrides for a single Claude Code install |
| `local-dev/**` | Maintainer proxy/demo only (gitignored; not in this remote) |

## This machine’s Claude Code (not the kit)

If your local Claude Code session needs extra allows (proxy, personal paths), put them in
**`.claude/settings.local.json`** (gitignored). The ship kit must not depend on them.
