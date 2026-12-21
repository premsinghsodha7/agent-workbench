---
name: database-migration
description: Plan and verify a database schema or data migration with compatibility and recovery in mind.
---

# Database Migration

Inspect the current schema, supported database versions, data volume, consumers, and deployment process. Identify data invariants, lock and downtime risks, sensitive data, and whether old and new application versions must coexist.

Design incremental, compatible schema and data changes where feasible. Consider backfill, validation, indexes, null handling, and a recovery or roll-forward plan. Do not run destructive migrations or touch production data without explicit authorization and an appropriate backup or recovery plan.

Test on representative non-production data when available, verify counts and invariants as well as application behavior, and report duration and environment limitations. A migration that applies successfully does not by itself establish that the data is correct.
