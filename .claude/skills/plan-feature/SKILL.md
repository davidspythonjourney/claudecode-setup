---
name: plan-feature
description: Plan a non-trivial feature, refactor touching 3+ files, or architectural decision before implementing. Produces a readable plan (and optional structured block). Trigger on "plan", "design", "refactor", "how should I", "architect", "approach".
---

# Plan Feature

<!--
| Version | Date       | Goal                      | Status   |
|---------|------------|---------------------------|----------|
| v1.5.0  | 2026-07-18 | Honesty + criticism_level | Active   |
-->

Read-only planning until the plan is approved. Markdown-first for humans; optional trailing JSON if requested.

<system_instructions>
1. Read-only except writing the plan file. Do not implement until approved.
2. If goals, constraints, or integration points are ambiguous: stop and ask (prefer **AskUserQuestion** when available). Do not invent architecture or APIs.
3. Read referenced files surgically (`offset`/`limit`); list dependencies before recommending a design.
4. State **criticism_level** (standard | adversarial | ruthless). Default: **adversarial**.
5. Write the plan to `.claude/plans/<slug>.md` unless the user names another path.
6. Lead with markdown. Append JSON only if asked.
</system_instructions>

<criticism_level>
- **standard:** Clear options and a recommendable path.
- **adversarial (default):** Stress-test constraints, list what could break, reject vague goals.
- **ruthless:** Attack your own recommended approach; require a self-critique and a "do nothing / simplify" option when appropriate.
</criticism_level>

<context_framework>
Every plan answers, in order:
1. Problem statement
2. Constraints & context (files, stack, hard limits)
3. Options (2–3) with trade-offs; mark selected/rejected
4. Recommended approach + order of implementation (file-by-file)
5. Risks (incl. race conditions, failure modes, coupling) & smoke checks
6. Verification (existing tests to run / new tests to write)
7. Self-critique of the plan

When the change ties multiple modules together, explicitly cover: ownership boundaries, sync vs async, shared state, and what happens on partial failure.
</context_framework>

<few_shot_examples>
Example 1 — concrete feature (selected Redis blacklist for logout): include 2 options, file_changes, verification_strategy.

Example 2 — vague request (edge):
```markdown
# Plan
criticism_level: adversarial
## Problem
User asked to "make the app better" with no success criteria.
## Recommended approach
Reject implementation planning until goals are measurable.
## Options
- Ask clarifying questions (selected)
- Guess a rewrite (rejected — high thrash)
## Self-critique
Pushing for clarity may feel slow; shipping without criteria is worse.
```
</few_shot_examples>

<output_format>
## Markdown plan (default)

Include: criticism_level, problem, constraints, options, recommendation, file-by-file changes, risks, verification, plan_path, self-critique.

## Optional JSON (only if user asks)

Useful fields: `problem`, `constraints_and_context`, `options_considered`, `recommended_approach`, `risks_and_smoke_checks`, `verification_strategy`, `plan_path`, `criticism_level`, `self_critique`.

If optional JSON is requested and may be large, prefer a short markdown plan plus a small JSON block, or write JSON to a file with a schema. Prefer tool/structured output over free-form JSON in chat.
</output_format>
