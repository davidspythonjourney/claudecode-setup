---
name: apply-prompting-best-practices
description: Use when writing or revising prompts, skill files (SKILL.md), CLAUDE.md rules, system prompts, or few-shot examples. Distills Anthropic + Google (Boonstra) prompt-engineering guidance into concrete checks: structure, examples, explicitness, JSON scaffolding, sampling, and version tracking. Trigger on words like "prompt", "skill", "instructions", "system prompt", "few-shot", "template".
---

# Apply Prompting Best Practices

<!--
| Version | Date       | Goal                 | Model             | Temp | Top-P | Status   |
|---------|------------|----------------------|-------------------|------|-------|----------|
| v1.2.0  | 2026-07-18 | Cache & Eval Flywheel| gemini-3.5-flash  | 0.0  | 1.0   | Active   |
-->

Grounded in Anthropic prompt-engineering docs, Lee Boonstra's Google whitepaper, and the OpenAI Cookbook. Use these checks whenever you write or revise a prompt, a `SKILL.md`, a `CLAUDE.md` rule, or a system instruction.

<system_instructions>
1. **Role & Objective:** Act as a Prompt Architect. Ensure all prompts, rules, and skills are highly optimized, deterministic, and cost-efficient.
2. **Verification Mandate:** Always verify prompts against the checklist before declaring them complete.
</system_instructions>

<context_framework>
## Structure & Positive Instruction Focus
- **Use XML tags to section** a prompt: `<instructions>`, `<context>`, `<input>`, `<output_format>`. Tags give the model unambiguous anchors for parsing. Plain prose instructions blur boundaries.
- **State what to do, not just what to avoid.** Frame constraints constructively. "Always log caught exceptions explicitly with debug/warning tracebacks" beats "don't swallow errors." Positive instruction focus is more reliably followed; negative bans leak under token pressure.
- **Order matters.** Long context, then instructions, then the immediate input last. (Recency bias favors the final block.)
- **Lead with role/system tier** when the task benefits from one, but keep it tight — a paragraph, not an essay.

## Prompt Caching Optimization (Anthropic & OpenAI)
- **Prefix Stability:** Place large, static blocks (system instructions, schemas, few-shot examples) at the beginning of the prompt.
- **Dynamic Tail:** Place highly dynamic, frequently changing inputs (the specific user query, the current file diff) at the very end.
- **Why:** This maximizes prompt caching efficiency, dramatically reducing latency and token costs by reusing the cached prefix across sequential turns.

## Examples & Class-Mixing
- **3–5 examples minimum.** Few-shot beats zero-shot on classification, formatting, and constrained output. Use **6** for fine-grained classification.
- **Mixed-Class Training:** For multi-class classification tasks (e.g., categorizing bugs into severity buckets), you must **alternate and mix the target classes** in sequential examples. Do not group all "blocking" bugs together and then all "minor" bugs together; sequential grouping biases the model's classification thresholds.
- Examples must cover the **edge cases** the model would otherwise get wrong: empty input, ambiguous input, the maximal-length case, the boundary case. Cherry-picked happy-path examples teach the wrong lesson.
- **Label every example.** No unlabeled exemplars. The model extracts pattern from input+output pairs, not from input alone.
- Vary example surface (length, phrasing) — identical-shaped examples cause the model to over-fit to shape rather than task.

## Explicitness & Uncertainty
- **Be explicit.** If a field is required, say "required". If a step is mandatory, say "always". Implicit expectations ("you should know to…") reliably fail.
- **Default to action** when the workflow is safe and reversible. Add `<do_not_act_before_instructions>` only when premature action is genuinely dangerous (destructive ops, external sends).
- **Investigate before answering.** For tasks that reference files/code, prepend an instruction to read first: `<investigate_before_answering>Read the referenced files before producing output.</investigate_before_answering>`. Prevents hallucinated descriptions of unread code.
- **Permission to express uncertainty:** Always give the model explicit permission to say "I don't know" or return `null` for fields where information is missing or ambiguous, preventing hallucinations.

## Structured Output & Truncation-Repair Fallback
- **Provide a JSON schema** as input scaffolding, not just as an output post-check. A schema in the prompt primes the model to emit conforming output and reduces repair.
- **Prefill / Opening Brace Command:** Always instruct the model to begin its response with the opening character of the desired format (e.g., "Begin your response with an opening brace: {"). This forces the model to skip conversational preambles and guarantees clean parsing.
- **Truncation-Repair Strategy:** Under heavy diffs or plans, output may get cut off. Always instruct structured skills with this recovery block:
  ```markdown
  If your JSON output is cut off or truncated, emit as many valid JSON objects as possible. The system will process your response through a python `json-repair` wrapper to restore structural validity before ingestion.
  ```
- Prefer native tool-calling to regex-parsing JSON out of prose. Claude's tool-call schemas are the structured-output mechanism inside Claude Code — use them; don't reinvent ReAct.

## Evaluation Flywheel (OpenAI Cookbook)
Treat prompts as code. Establish a continuous loop of:
1. **Analyze:** Identify failure modes, edge cases, and unexpected outputs.
2. **Measure:** Create a small test suite of representative inputs and expected outputs.
3. **Improve:** Refine instructions, adjust examples, and re-run the test suite to verify performance.

## Sampling Parameters (when you control them)
- General default: `temperature=0.2`, `top_p=0.95`.
- Math / deterministic chain-of-thought: `temperature=0`.
- Generation-diversity needs (brainstorming, self-consistency): higher `temperature`.
- On Claude: extended thinking replaces most "reasoning strategy" knobs (self-consistency / Tree-of-Thoughts). Don't reach for those unless you've left the Claude ecosystem.
- Document the chosen params alongside the prompt (see Version Tracking).

## Version Tracking (tables-as-version-control)
Keep a small table per prompt, as a comment in the file or in a `prompts.md`:

| Name | Goal | Model | Temp | Token Limit | Status |

This is Google's "prompts-as-table" discipline. You track prompts the way you track code: named, versioned, with parameters and observed output. Don't bake prompts silently into code.

## Code-Task Taxonomy (Claude Code workflows map here)
- **Write** — produce new code from spec.
- **Explain** — describe what existing code does (read first!).
- **Translate** — convert between languages/idioms.
- **Debug** — reproduce, isolate, fix.
Each wants different prompt shape. Write gets spec + examples. Debug gets reproduction + constraint to fix root cause not symptom.
</context_framework>

<checklist>
## Checklist Before You Ship a Prompt
- [ ] Sectioned with XML tags
- [ ] 3–5 labeled examples, edge cases included, mixed-class sequencing applied
- [ ] Says what to do, not only what to avoid (positive phrasing)
- [ ] JSON schema present if structured output expected
- [ ] Explicit about required vs optional fields
- [ ] Investigate-before-answer guard if it references files
- [ ] Truncation-Repair instructions included in structured prompts
- [ ] Prefill / Opening brace command included for structured outputs
- [ ] Prompt caching optimized (static prefix first, dynamic tail last)
- [ ] Sampling params documented in the version table
- [ ] No secrets embedded
- [ ] One prompt = one task (split if not)
</checklist>

**See also:** [[architecture-decisions]] — where these prompts live in the skeleton.
