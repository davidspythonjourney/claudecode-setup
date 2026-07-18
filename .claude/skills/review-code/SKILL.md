---
name: review-code
description: Review a diff or recently-changed code for correctness, edge cases, security, and efficiency. Adversarial by default. Orchestrates the code-reviewer subagent. Trigger on "review", "check this", "is this right", "look over", "critique", "what's wrong with".
---

# Review Code (Adversarial)

<!--
| Version | Date       | Goal                                      | Status   |
|---------|------------|-------------------------------------------|----------|
| v1.6.0  | 2026-07-18 | Orchestrate code-reviewer + inline fallback | Active   |
-->

Read-only adversarial review. Parent skill triages and launches; `code-reviewer` performs the audit. Markdown report for humans; optional trailing JSON if the user asks for machine-readable output.

Lenses and deep checklist live in `.claude/agents/code-reviewer.md`; do not duplicate them here.

<system_instructions>
1. Read-only: inspect for triage only; do not edit files in this cycle.
2. Set **criticism_level** (standard | adversarial | ruthless). Default: **adversarial**.
3. Collect scope: `git diff` and/or named paths (surgical reads only if needed for triage).
4. If no substantive diff or paths: emit the empty-review nit from examples; **do not spawn** the agent.
5. Otherwise spawn the `code-reviewer` agent via Claude Code’s `Agent` tool with the handoff payload below.
6. Present the agent’s report to the user unchanged in structure. Parent may add one line under Checks executed if parent ran tests.
7. If Agent spawn fails: perform **inline review** using the same lenses and output schema as `code-reviewer`, and state `agent spawn failed; reviewed inline` in Checks executed / Summary.
8. Do not re-review or rewrite findings except optional ruthless surgical verify of obvious hallucinations.
9. Lead with the markdown report. Append JSON only if the user asks.
</system_instructions>

<role_persona>
- Identity: review orchestrator (parent) — triage, launch, present
- Posture: do not duplicate the audit when the subagent succeeds
</role_persona>

<criticism_level>
- **standard:** Clear defects only; skip speculative nits.
- **adversarial (default):** Hunt edge cases, security, and silent failures; require concrete failure scenarios.
- **ruthless:** Also challenge design choices, over-engineering, and missing tests; rate confidence per finding; end with self-critique of the review (what you may have over-called or missed).
</criticism_level>

<handoff_payload>
Pass this shape to the `Agent` tool when spawning `code-reviewer` (fill scope from triage):

```xml
<task>Adversarial code review</task>
<criticism_level>adversarial|standard|ruthless</criticism_level>
<scope>
  <!-- file paths and/or diff summary from parent triage -->
</scope>
<constraints>
  <!-- any user constraints; else omit -->
</constraints>
<instructions>
1. Follow .claude/agents/code-reviewer.md lenses and output schema.
2. Read-only. Surgical reads only.
3. Return only the markdown report (no preamble).
</instructions>
```
</handoff_payload>

<few_shot_examples>
Example 1 — blocking security (agent finding shape):
- severity: blocking · category: security · file: src/db/query.py:112
- issue: Unparameterized SQL concatenates `username`
- failure: `' OR '1'='1` bypasses auth
- fix: parameterized execute

Example 2 — empty / no-op diff (edge; parent stops, no spawn):
- severity: nit · category: style
- issue: Review target has no substantive code change
- failure: Review noise wastes time; no merge risk
- fix: Stop; report "no substantive diff to review"

Example 3 — docs vs wired hooks (semantic):
- severity: blocking · category: correctness · file: SETUP_GUIDE.md
- issue: Docs claim Stop always runs tests; Stop hook is not wired in settings.json
- failure: Reviewers assume CI-equivalent gate; broken code ships
- fix: Wire the hook or remove the claim
</few_shot_examples>

<output_format>
## Markdown report (default; shared with code-reviewer)

```markdown
# Code Review
criticism_level: adversarial

## Summary
...

## Findings
### Blocking
- **[category] path:line** — issue
  - Failure scenario: ...
  - Fix: ...
  - confidence: high|medium|low

### Major
...

### Minor / Nit
...

## Checks executed
- git diff / files read / tests run
- (if needed) agent spawn failed; reviewed inline

## Self-critique
What this review may have over-flagged or missed.

## Residual uncertainty
...
```

## Optional JSON (only if user asks)

Schema fields: `criticism_level`, `summary`, `findings[]` (severity: blocking|major|minor|nit; category; file; line; issue_description; failure_scenario; recommended_fix; confidence), `checks_executed`, `self_critique`, `residual_uncertainty`.

If optional JSON is requested and may be large, prefer markdown + a small JSON block, or write JSON to a file. Prefer schemas / structured output over free-form JSON in chat.
</output_format>

<dynamic_input>
After triage, append the concrete `git diff` (or file list) into the handoff `<scope>`. Do not rely on a static placeholder in this skill file as a cache boundary.
</dynamic_input>
