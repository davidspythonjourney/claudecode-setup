---
name: db-schema
description: Scoped to migrations and DB models. Enforces relational safety, explicit indexing, concurrency strategies (row locks), and safe backward-compatible database migrations using positive instructions.
paths:
  - "migrations/**/*"
  - "src/models/**/*"
  - "src/db/**/*"
---

# Database Schema & Migration Rules

<!--
| Version | Date       | Goal              | Status   |
|---------|------------|-------------------|----------|
| v1.2.0  | 2026-07-18 | Model-agnostic    | Template |
-->

These rules apply automatically when editing database models, schemas, or migrations.

## Concurrency & Safety
- **Explicit Row Locks:** When updating numeric counters, balances, or state flags that can be concurrently modified, use row-level locking (`SELECT FOR UPDATE` or optimistic concurrency counters) to prevent race conditions.
- **Transaction Boundaries:** Keep transactions as short and scoped as possible. Complete all third-party HTTP calls, disk writes, and heavy computations before opening or after committing a database transaction. This prevents table locks and keeps connection pools highly available.
- **Signed/Unsigned Integers:** Ensure primary and foreign keys are type-consistent. Use BigInt (`INT8`) for any ID column that grows over time.

## Indexing Mandate
- **Foreign Keys:** Create an explicit index for every foreign key column. Explicit indexes are required on foreign keys to prevent table scans on joins and deletes.
- **Unique Constraints:** Define unique constraints at the database level to guarantee integrity across concurrent writes.

## Safe Migration Guidelines
- **Zero-Downtime:** Ensure all migrations are backward-compatible with the immediately preceding application version.
  - *Adding columns:* Always define new columns as nullable or assign a safe default value.
  - *Renaming/Deleting columns:* Execute column shifts in a robust 3-phase sequence:
    1. Add the new column, and dual-write to both old and new columns.
    2. Backfill the existing data from the old column to the new column.
    3. Update the application to read solely from the new column, then safely drop the old column in a separate subsequent migration.
- **Check Constraints:** Enforce domain rules (e.g., `price >= 0`) via DB check constraints.
- **Parameterized Query Safety:** Always utilize parameterized query patterns and ORM models to enforce SQL execution safety.
- **Migration Schema Enforcement:** Always execute schema modifications through version-controlled database migrations.
- **Secure Credentials:** Manage database secrets and connections strictly via environment variables, keeping configurations clean of credentials.
