---
name: tdd-cycle
description: Use when implementing a new feature or fixing a bug using Test-Driven Development (TDD). Enforces writing tests first, running them to observe failure, implementing the minimal code to pass, and refactoring. Trigger on "tdd", "test first", "write tests first", "tdd cycle".
---

# TDD Cycle (Red-Green-Refactor)

<!--
| Version | Date       | Goal                         | Status   |
|---------|------------|------------------------------|----------|
| v1.1.0  | 2026-07-18 | Opt-in TDD; model-agnostic   | Active   |
-->

Use when the user asks for TDD or test-first work. Prefer TDD for core business logic and utilities; direct implementation is fine for glue, config, and UI scaffolding unless the user requires tests first.

<system_instructions>
1. When this skill is active: write a failing test before implementation code for the behavior under change.
2. Run the relevant tests after each phase. Do not assume code works without a test oracle.
3. Do not force TDD on every file in the repo — scope to the requested behavior.
</system_instructions>

<context_framework>
Follow the Red-Green-Refactor cycle systematically:

1. **RED (Write Test First):**
   - Identify the requirements and boundaries of the new feature or bug fix.
   - Write a focused, isolated test that asserts the expected behavior.
   - Run the test suite and observe the test fail. This proves the test is valid and not a false positive.

2. **GREEN (Implement Minimal Code):**
   - Write the absolute minimum implementation code required to make the test pass.
   - Do not write speculative code or add premature abstractions.
   - Run the test suite and verify all tests pass.

3. **REFACTOR (Clean Up):**
   - Refactor both the implementation and test code for readability, efficiency, and style.
   - Ensure no duplicate logic is introduced.
   - Run the test suite again to check that existing behavior still passes.
</context_framework>

<few_shot_examples>
Example 1:
- **Step 1 (Red):** Write `test_calculate_total` in `tests/test_cart.py` asserting that an empty cart returns 0. Run tests -> Fails (ImportError or AttributeError).
- **Step 2 (Green):** Create `calculate_total` in `src/cart.py` returning `0`. Run tests -> Passes.
- **Step 3 (Refactor):** Clean up imports and add docstring to `calculate_total`. Run tests -> Passes.
</few_shot_examples>
