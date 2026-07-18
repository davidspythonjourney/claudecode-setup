---
name: apply-prompting-best-practices
description: Audit or revise an existing prompt, SKILL.md, CLAUDE.md rule, or system instruction against a concrete checklist. Use when the artifact already exists and needs critique. For creating a new prompt from scratch, use write-prompt instead. Trigger on "audit prompt", "check this skill", "apply prompting best practices", "review this prompt".
---

# Apply Prompting Best Practices (Audit)

<!--
| Version | Date       | Goal                      | Status   |
|---------|------------|---------------------------|----------|
| v1.4.0  | 2026-07-18 | Kit canonical XML tags    | Active   |
-->

Grounded in Anthropic docs, Lee Boonstra's Google whitepaper, and OpenAI Cookbook (Evaluation Flywheel). **Role split:** this skill *audits*; `write-prompt` *authors*.

<system_instructions>
1. Act as a Prompt Auditor: find weak claims, missing edges, and over-engineering — including in your own suggestions.
2. Prefer surgical edits over rewrites. Do not invent frameworks.
3. State criticism_level (standard | adversarial | ruthless). Default: adversarial.
</system_instructions>

<criticism_level>
- **standard:** Flag clear defects and missing required structure.
- **adversarial (default):** Assume the prompt fails under pressure; demand edge cases, honest claims, and cache-safe ordering.
- **ruthless:** Also attack overconfidence, academic branding without ops, fake automation, and checklist theater. Require a short self-critique of your audit.
</criticism_level>

<context_framework>
## Structure & Positive Instruction Focus
- **Kit canonical tags:** `<system_instructions>`, `<role_persona>`, `<criticism_level>`, `<context_framework>`, `<few_shot_examples>`, `<output_format>`, `<dynamic_input>` (plus skill-specific peers such as `<interview_protocol>`, `<delegation_protocol>`, `<handoff_payload>`).
- Generic Anthropic examples may use `<instructions>` / `<context>` / `<input>` — when auditing this kit, map those to the kit tags above.
- Prefer positive phrasing for guidance. Keep hard bans negative when needed ("never commit secrets").
- Authoring order: static blocks (instructions, schemas, examples) first; dynamic input last. This is *authoring discipline* for prefix reuse — not a promise of 50% cost savings inside Claude Code.

## Opening-character instruction (not API prefill)
- Optional soft steering: "Begin with `{`" or "emit JSON only; no preamble."
- This reduces conversational filler; it does **not** hard-enforce schema validity.
- Prefer native tool-calling / structured-output schemas when a hard contract is required.
- Do not call this "prefill" — API assistant-turn prefills are a different, often-deprecated mechanism.

## Examples
- Classification / constrained output: 3–5 labeled examples (6 for fine-grained classes), mixed-class order, edge cases included.
- Tiny operational prompts (hooks, one-liners): examples optional; do not force the full checklist.

## Explicitness
- Mark required vs optional fields.
- For file/code tasks: instruct read-before-answer.
- Allow "I don't know" / `null` when information is missing.

## Structured output & truncation
- Prefer tool calls / structured output / Pydantic (or dataclasses + validators) over free-form JSON in chat.
- Put a JSON schema in the prompt only as scaffolding when structured output is expected.
- Do not claim automatic JSON repair exists in this kit.

## Evaluation loop (OpenAI Cookbook — conceptual)
Treat prompts as code when stakes are high:
1. **Analyze** failure modes
2. **Measure** with a small fixed test set
3. **Improve** and re-run
Documenting the loop is not the same as having evals; note the gap if none exist.

## Sampling (when you control the API)
- Defaults: temperature ~0.2, top_p ~0.95; temp 0 for deterministic math/CoT.
- In Claude Code: prefer extended thinking over multi-sample self-consistency / Tree-of-Thoughts unless you are outside that harness.
</context_framework>

<checklist>
### Always
- [ ] Sectioned with kit canonical tags (or clear equivalent)
- [ ] Says what to do; hard bans stay explicit when needed
- [ ] No secrets embedded
- [ ] One prompt = one task (split if not)
- [ ] Claims match reality (no fake automation / guarantee language)

### When structured or classification-heavy
- [ ] Schema present if structured output expected
- [ ] Required vs optional fields explicit
- [ ] 3–5 labeled examples with edge cases / mixed classes (if classification)
- [ ] Opening-character or "no preamble" instruction if parsing prose is a risk
- [ ] Truncation note + manual repair path if large JSON is expected
- [ ] Static-first / dynamic-last authoring order

### Criticism close-out
- [ ] criticism_level stated
- [ ] At least one self-critique of the audit ("what I might have over-flagged")
</checklist>

**See also:** `write-prompt` for authoring new prompts.
