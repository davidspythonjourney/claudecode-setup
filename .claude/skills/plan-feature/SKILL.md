---
name: plan-feature
description: Use when planning a non-trivial feature, refactor touching 3+ files, architectural decision, or anything ambiguous before implementing. Produces a plan file with problem, constraints, options, recommended approach, file-by-file changes, risks, and verification. Trigger on "plan", "design", "refactor", "how should I", "architect", "approach".
---

# Plan Feature (XML & Schema Structured)

This skill enforces a logical, traceable engineering planning cycle. It uses a structured three-tier taxonomy and embeds explicit JSON Schema input scaffolding to guarantee logical and complete plans.

<system_instructions>
1. **Capabilities & Constraints:** You are read-only during planning. Do not edit, create, or delete any files (other than writing to the plan file) until the plan is approved.
2. **Analysis Mandate:** You must read the referenced files surgically (`offset`/`limit`) and list dependencies BEFORE recommending a design.
3. **Strict Structural Compliance:** Your final plan must conform exactly to the schema inside `<input_scaffolding>`.
</system_instructions>

<context_framework>
Every plan must answer the following in logical order:
1. **Problem Statement:** What user intent is being solved.
2. **Constraints & Context:** Current files, tech stack boundaries, non-negotiable limitations.
3. **Options Considered:** 2-3 approaches with decisive trade-offs.
4. **Recommended Approach & Order of Implementation:** File-by-file changes list.
5. **Risks & Smoke Checks:** What could break and how to catch it fast.
6. **Verification Checks:** Specific tests that prove correctness.
</context_framework>

<input_scaffolding>
Your written plan must conform to this schema:
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "EngineeringPlan",
  "type": "object",
  "properties": {
    "problem": { "type": "string" },
    "constraints_and_context": {
      "type": "object",
      "properties": {
        "files_involved": { "type": "array", "items": { "type": "string" } },
        "limitations": { "type": "array", "items": { "type": "string" } }
      },
      "required": ["files_involved", "limitations"]
    },
    "options_considered": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": { "type": "string" },
          "tradeoff_reason": { "type": "string" },
          "status": { "type": "string", "enum": ["selected", "rejected"] }
        },
        "required": ["name", "tradeoff_reason", "status"]
      }
    },
    "recommended_approach": {
      "type": "object",
      "properties": {
        "file_changes": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "file": { "type": "string" },
              "change_summary": { "type": "string" },
              "rationale": { "type": "string" }
            },
            "required": ["file", "change_summary", "rationale"]
          }
        },
        "order_of_execution": { "type": "array", "items": { "type": "string" } }
      },
      "required": ["file_changes", "order_of_execution"]
    },
    "risks_and_smoke_checks": {
      "type": "array",
      "items": { "type": "string" }
    },
    "verification_strategy": {
      "type": "object",
      "properties": {
        "existing_tests_to_run": { "type": "array", "items": { "type": "string" } },
        "new_tests_to_write": { "type": "array", "items": { "type": "string" } }
      },
      "required": ["existing_tests_to_run", "new_tests_to_write"]
    }
  },
  "required": [
    "problem",
    "constraints_and_context",
    "options_considered",
    "recommended_approach",
    "risks_and_smoke_checks",
    "verification_strategy"
  ]
}
```
</input_scaffolding>

<json_truncation_handling>
If your JSON output is cut off or truncated due to token limit constraints, emit as many valid JSON objects as possible. The system will process your response through a python `json-repair` wrapper to restore structural validity before ingestion.

Begin your response with an opening brace: {
</json_truncation_handling>