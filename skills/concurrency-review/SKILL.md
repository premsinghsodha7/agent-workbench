---
name: concurrency-review
description: Review concurrent operations for race conditions and data consistency.
---

# Concurrency Review

Identify shared state, callers, ordering assumptions, and actual synchronization guarantees. Trace interleavings around reads, writes, cancellation, retries, and partial failures. Distinguish a reproducible defect from a possible race.

Prefer existing synchronization and transaction mechanisms; consider idempotency, deadlocks, and recovery where relevant. Use deterministic coordination in tests rather than relying on sleeps. Verify the resulting behavior and report which interleavings and environments were not tested.
