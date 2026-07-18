---
name: delegate-research
description: Use when tasked with exploring a new codebase, running broad-breadth searches, analyzing multi-file systems, or mapping files before a plan. Spawns fresh-context subagents to isolate reads, keeping the main thread lean. Trigger on "explore", "search", "map the files", "find how Z works", "delegate research".
---

# Delegate Research to Subagents

<!--
| Version | Date       | Goal                         | Status   |
|---------|------------|------------------------------|----------|
| v1.3.0  | 2026-07-18 | Kit XML structure            | Active   |
-->

The context window is the primary constraint. This skill teaches you how to keep the main conversation lean by routing codebase mapping, broad searches, and heavy exploration to fresh-context subagents.

<system_instructions>
1. Prefer delegation for broad or multi-file exploration; read inline for known small targets.
2. Spawn research subagents via Claude Code’s `Agent` tool. Keep implementation edits on the main thread.
3. Bring only verified facts back to the parent; strip tool-call narrative.
4. Verify returned `path:line` pointers with surgical `Read` before using them in a plan.
</system_instructions>

<delegation_protocol>
## When to Delegate (vs. read inline)
- **Delegate:**
  - Grep sweeps across directories (e.g., "Find every place where X is called in the backend.")
  - Multi-system traces (e.g., "How does the auth flow work from endpoint to database?")
  - Breadth exploration (e.g., "Generate a map of the `src/` directory with brief comments.")
  - Reading files over 500 lines when searching for a single symbol.
- **Read Inline:**
  - Reading a file you already know contains the target logic.
  - Quick single-file reads under 150 lines.
  - Verifying a specific line number from a known file.

## How to run it
1. **Define the Scope:** Formulate a precise, narrow prompt for the subagent. Ask: "Find the entry point of file X, trace its calls to Y, and return a list of file_path:line references."
2. **Launch the Subagent:** Call the `Agent` tool. Give it a specific name (e.g., `researcher`, `archeologist`) and model (standard default is usually correct).
3. **Format the Return:** Instruct the subagent to return a **structured summary** or raw data (JSON). Keep the subagent’s internal chat transcript out of the main thread.
4. **Digest the Result:** Bring *only* the verified facts back to the main thread. Strip out the "I ran these 15 grep commands" narrative.

## Prompting the Subagent
Use this template for research prompts:

```xml
<task>Trace the implementation of [symbol/feature] in [path]</task>

<instructions>
1. Locate the definition of [symbol] and trace its execution path.
2. Only read files directly related to this trace using offset/limit. Do not read unrelated blocks.
3. List your findings in order of execution.
4. Return a structured list: path:line - short summary of what it does.
5. Do not include commentary, greeting, or conversational filler. Output the findings directly.
</instructions>
```

## Best Practices
- **Keep starting prompts clean:** Provide only the necessary context to the subagent. Keep your main chat history out of the subagent’s context.
- **Isolate implementation to the main thread:** Limit research subagents strictly to exploration and reporting. Keep all code writing and file modifications in the main thread (or use worktree isolation if doing parallel builder agents).
- **Verify subagent findings:** Always verify the returned file_path:line pointers exist in your own context using surgical `Read` calls before recommending them in a plan.
</delegation_protocol>

**See also:** context protection is the core constraint; keep parent thread lean.
