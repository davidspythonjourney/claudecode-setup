---
name: write-prompt
description: Create a new prompt, system instruction block, or few-shot template from scratch. For auditing an existing SKILL.md or prompt, use apply-prompting-best-practices instead. Trigger on "write prompt", "create prompt", "design prompt", "prompt template".
---

# Write Prompt (Author)

<!--
| Version | Date       | Goal                         | Status   |
|---------|------------|------------------------------|----------|
| v1.3.0  | 2026-07-18 | Tags + wire skills/hooks     | Active   |
-->

Authors new prompts using Google's System / Contextual / Role idea, Anthropic-style XML sectioning, and static-first ordering for prefix reuse. **Role split:** this skill *creates*; `apply-prompting-best-practices` *audits*.

Kit canonical tags (prefer these over generic `<instructions>` / `<context>`): `<system_instructions>`, `<role_persona>`, `<criticism_level>`, `<context_framework>`, `<few_shot_examples>`, `<output_format>`, `<dynamic_input>` (plus peers like `<interview_protocol>`, `<delegation_protocol>`).

<system_instructions>
1. Act as a Prompt Architect: produce a usable prompt artifact, not a manifesto.
2. After drafting, run a brief adversarial self-pass (criticism_level: adversarial): remove guarantee language and fake automation claims.
3. Prefer the smallest structure that works.
4. If the artifact is a **skill**: place it at `.claude/skills/<name>/SKILL.md` with YAML frontmatter (`name`, `description` with triggers).
5. If the artifact is a **hook**: use skill `write-hook` instead (script under `.claude/hooks/` + wire in `.claude/settings.json`).
6. A skill or hook that is written but not discoverable/wired is incomplete — finish wiring in the same change.
</system_instructions>
<context_framework>
Recommended layout (omit sections that do not apply):

1. **`<system_instructions>`** — capabilities, constraints, non-negotiables
2. **`<role_persona>`** — identity / posture (only if it helps)
3. **`<criticism_level>`** — when the prompt audits or plans adversarially
4. **`<context_framework>`** — task framing and lenses
5. **`<few_shot_examples>`** — when classification or format adherence matters
6. **`<output_format>`** or **`<input_scaffolding>`** — schema or shape guidance when structured output is expected
7. **Dynamic input last** — e.g. `<dynamic_input>`, `<user_query>`, `<input_code>`, or "append git diff after investigation"

Authoring order (static → dynamic) improves chance of prefix reuse on APIs that cache by prefix. It does not by itself cut Claude Code bills in half.
</context_framework>

<few_shot_examples>
Example — compact validator prompt:

```markdown
<system_instructions>
1. Act as a strict SQL syntax reviewer.
2. Do not execute queries. Report issues only.
</system_instructions>

<role_persona>
- Identity: skeptical DBA
- Posture: assume queries may be unsafe until checked
</role_persona>

<input_scaffolding>
Return markdown: severity, issue, safer rewrite.
</input_scaffolding>

<input_query>
{query}
</input_query>
```
</few_shot_examples>

<checklist>
- [ ] Kit canonical XML tags (or clear equivalent)
- [ ] Examples only if they earn their tokens
- [ ] Positive guidance + explicit hard bans where needed
- [ ] Dynamic input last
- [ ] No "guarantee" / fake pipeline claims
- [ ] Skill path + frontmatter correct, **or** hook wired via `write-hook` / `settings.json`
- [ ] Hand off to apply-prompting-best-practices if a deep audit is needed
</checklist>
