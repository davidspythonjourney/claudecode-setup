---
name: api-design
description: Scoped to all files in src/api/. Enforces API routing best practices, schema-driven request validation, explicit status codes, exception wrapping, and stateless router logic using positive instructions.
paths:
  - "src/api/**/*"
  - "src/routers/**/*"
---

# API Design Rules

<!--
| Version | Date       | Goal              | Status   |
|---------|------------|-------------------|----------|
| v1.2.0  | 2026-07-18 | Model-agnostic    | Template |
-->

These rules apply automatically when you are working on files inside `src/api/` or `src/routers/`.

## Core Philosophy
The API router is a **thin coordination layer**. It must validate the incoming request, delegate the execution to a Service, wrap any raised exception, and return a clean, schema-conforming HTTP response. Keep routers lightweight by delegating business logic and database transactions entirely to the Service layer.

## Positive Guidelines & Best Practices
- **Schema-Driven Input:** Always validate incoming request payloads (such as JSON body, headers, or query parameters) using explicit input schemas (Pydantic / Zod). This guarantees type safety and structure validation at the gateway boundary.
- **Explicit Response Schema:** Always define an explicit response model or output schema for every router handler. Validating responses before sending prevents data leakages and guarantees contract consistency.
- **Semantic HTTP Status Codes:** Ensure every response maps to a clear, meaningful HTTP status code:
  - `201 Created` for resource creations.
  - `204 No Content` for successful empty responses (e.g., deletions).
  - `400 Bad Request` for validation failures or client-resolvable logic errors.
  - `401 Unauthorized` / `403 Forbidden` for authentication and permission boundaries.
  - `404 Not Found` when a target resource doesn't exist in storage.
  - `429 Too Many Requests` for rate limits.
- **Stateless Router Design:** Keep all routers completely stateless. Store session, database connection, and queue client pools in state-retaining modules or services, and inject them into handlers via dependency injection (FastAPI Depends / NestJS Inject).
- **Graceful Error Wrapping:** Wrap all caught exceptions and format them into standard, structured error JSON bodies before returning to the client:
  ```json
  {
    "error": {
      "code": "RESOURCE_NOT_FOUND",
      "message": "User with ID 104 does not exist.",
      "details": {}
    }
  }
  ```
- **Robust Exception Logging:** Always catch expected exceptions explicitly, and log complete traceback diagnostics and trace contexts on your service layers to facilitate debugging.
