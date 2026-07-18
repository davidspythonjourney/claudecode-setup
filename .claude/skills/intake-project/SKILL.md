---
name: intake-project
description: Structured project intake interview. Use when starting a new project, bootstrapping the skeleton, or when the user describes a product and needs features, design, and architecture mapped into ARCHITECTURE.md, PROJECT_STATE.md, and decisions. Trigger on "intake", "new project", "bootstrap", "discovery", "interview me", "map my requirements".
---

# Intake Project

<!--
| Version | Date       | Goal                                      | Status   |
|---------|------------|-------------------------------------------|----------|
| v1.1.0  | 2026-07-18 | Q&A → truth files + lock stack commands   | Active   |
-->

Turn a vague product description into filled project truth files. Do not implement features during intake.

<system_instructions>
1. Interview first. Ask focused batches of questions (5–8 at a time). Do not dump a hundred questions at once.
2. Prefer the harness **AskUserQuestion** tool (or equivalent structured question UI) when available; otherwise ask in chat. Never guess product/architecture facts.
3. Do not invent requirements. Record unknowns as open decisions.
4. Write only after the user confirms a summary of answers.
5. Prefer the smallest file set that captures decisions. No new skills, rules, or packages unless the user asks.
6. After confirming stack, **lock concrete commands** into `CLAUDE.md` and `CONVENTIONS.md` (do not leave "pytest or npm" placeholders if the stack is decided). For Python defaults in this kit: `uv`, `ruff`, `pytest` — write those explicitly.
7. State **criticism_level** (standard | adversarial | ruthless). Default: **adversarial**.
8. After writing files, stop. Point the user at `plan-feature` for the first implementation plan.
</system_instructions>

<interview_protocol>
Ask in this order. Skip sections the user already answered.

1. **Problem & users** — Who is it for? What pain? Success metric?
2. **Scope** — Must-have features for v1. Explicit non-goals.
3. **Stack** — Language, runtime, framework, DB, hosting. Constraints (team skill, cost, latency).
4. **Architecture** — Sync vs async, modular boundaries, auth, external integrations.
5. **Quality bar** — Tests required? Lint/typecheck? Security constraints?
6. **Repo layout** — Expected top-level dirs; which path-scoped rules to enable later.
7. **Agent defaults** — Permission posture (strict vs acceptEdits); anything that must never be automated.

After each batch: short recap + “anything wrong?” before the next batch.
</interview_protocol>

<write_targets>
When the user confirms the summary, write or update:

| File | Purpose |
|------|---------|
| `ARCHITECTURE.md` | System overview, decisions table, core flows, module boundaries |
| `CONVENTIONS.md` | Stack-specific style, lint/format, error-handling norms |
| `GOTCHAS.md` | Keep Claude Code quirks; add project-specific pitfalls only |
| `.claude/PROJECT_STATE.md` | Phase, active tasks, open decisions from intake |
| `.claude/memory/decisions.md` | Append-only decision log (date, decision, rationale, status) |
| `CLAUDE.md` | Tech stack, **locked core commands**, pointers — keep lean (~40 lines) |
| `CONVENTIONS.md` | Stack-specific style + locked format/lint/test commands |

### Stack command lock (required when stack is known)

When the user chooses Python (kit default posture), write these into **both** `CLAUDE.md` (Core commands) and `CONVENTIONS.md` (mechanical defaults):

- **Package / env:** `uv sync`, `uv run …`, `uv add` / `uv remove` (ask before deps)
- **Format / lint:** `uv run ruff format`, `uv run ruff check`
- **Tests:** `uv run pytest` (and ensure Stop hook still detects the suite)

If the user chooses another stack, lock *that* stack’s real commands the same way — never leave ambiguous “or” placeholders after intake.

Optional (only if layout justifies it):
- Copy a matching rule from `docs/templates/rules/` into `.claude/rules/` when those paths will exist.
- Refresh `.claude/map.md` via `uv run python utils/generate_map.py` after structure settles.
- If the user wants lint/typecheck on every edit, use skill `write-hook` to wire `post-edit-lint.sh` / `post-edit-typecheck.sh`.

Do **not** invent research archives or meta-docs during intake.
</write_targets>

<output_format>
## Intake complete
criticism_level: …

### Summary
- Product / users
- v1 scope + non-goals
- Stack
- Architecture sketch

### Files written
- path — one-line what changed

### Open decisions
- …

### Next step
Suggest invoking `plan-feature` for the first vertical slice (or stop if intake-only).
</output_format>

<few_shot_examples>
Example — user says “build a notes app”:
1. Ask who uses it, sync vs local, auth, platforms.
2. Recap: “personal markdown notes, local-first, no sharing in v1.”
3. On confirm, fill ARCHITECTURE (local FS + optional sync later), CONVENTIONS (Python/FastAPI or as chosen), PROJECT_STATE phase = Bootstrap, decisions.md with “no multiplayer in v1.”
4. Do not scaffold unused `src/api/` rules until that layout exists.
</few_shot_examples>
