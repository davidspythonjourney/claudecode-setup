---
name: testing
description: Scoped to all tests in tests/. Enforces test isolation, full logical assertions, test double (mocking) safety, TDD discipline, and a strict Step-Back Debugging Protocol on failure.
paths:
  - "tests/**/*"
  - "**/test_*.py"
  - "**/*.test.ts"
  - "**/*.spec.ts"
---

# Testing Rules & Step-Back Debugging Protocol

<!--
| Version | Date       | Goal              | Status   |
|---------|------------|-------------------|----------|
| v1.3.0  | 2026-07-18 | Model-agnostic    | Template |
-->

These rules apply automatically when writing, modifying, or debugging tests.

## Philosophy of Verification
A change is not verified because it "should pass." It is verified because a test **forcefully asserts** the correct behavior and fails when the behavior is incorrect.

## Rules & Constraints
- **Absolute Isolation:** Ensure tests are completely independent and isolated. Reset database state, clear transactions, and flush mock registries (`mock.reset_mock()`) before or after each test run. Design tests to pass in any random execution sequence.
- **Robust Mocking:** Mock strictly at the boundary of your system (external APIs, queues, third-party clients). Maintain real database query interfaces and internal service logic during testing, unless explicitly simulating connection failures. This prevents fragile tests that pass even when the system is broken.
- **Logical Assertions:** Assert real, concrete outcomes.
  - *Bad:* `assert result is not None`
  - *Good:* `assert result.id == 42 and result.status == "processed"`
  - Always assert response payloads, database state changes, and side-effects.
- **Idempotency Verification:** If an action is designed to be idempotent, execute it **twice** and assert that the secondary invocation has no stateful side-effects.

---

## Step-Back Debugging Protocol (Mandatory on Test Failure)
Do not default to a naive trial-and-error change loop when a test fails. You must execute this step-back reasoning sequence BEFORE editing any file:

### Phase 1: Abstract (The Step-Back)
Stop and ask:
- *"What high-level architectural contract or boundary is this test trying to assert?"*
- Identify the system boundary (API body validation, DB transaction, service exception handler).
- State the broader subsystem relationship first before looking at the immediate failure line.

### Phase 2: Trace (Systematic step-by-step trace)
Perform a systematic step-by-step trace of the execution path:
1. Locate the exact line of the failure and the stack trace.
2. Read the inputs supplied to the system under test in the test definition.
3. List the states of any mock objects or database tables before the invocation.
4. Step-by-step trace how the input flows through the application layers.
5. Identify exactly where the system state diverged from the expected output.

### Phase 3: Repair (Targeted Fix)
- Write down the root cause in a single, clear sentence.
- Propose a fix that corrects the **subsystem logic**, not just the symptom in the test.
- Verify the fix does not break backward-compatibility with other callers of that subsystem.
- Modify the minimum necessary code to fulfill the contract. Avoid speculative edits.
