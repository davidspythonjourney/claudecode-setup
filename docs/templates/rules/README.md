# Path-scoped rule templates

Copy into `.claude/rules/` only when the matching directories exist in the project (e.g. after `intake-project`).

| Template | When to enable |
|----------|----------------|
| `api-design.md` | `src/api/` or `src/routers/` exists |
| `db-schema.md` | DB/model paths from the template frontmatter exist |
| `testing.md` | `tests/` (or template paths) exist |
