---
name: database-query-tuning
description: Investigate a slow database query while preserving results and operational safety.
---

# Database Query Tuning

Identify the query, database version, schema and indexes, representative data volume, baseline latency, and execution context. Obtain a safe execution plan and measurements from an authorized environment; redact sensitive query parameters and avoid running expensive queries against production without permission.

Form a specific hypothesis about the bottleneck and consider the relevant access path, selectivity, joins, pagination, or workload. Compare possible changes using the database's supported tools. Account for index write overhead, storage, locking, and migration risks.

Verify result equivalence including ordering and boundary cases, then compare timings and plans under comparable conditions. Report actual measurements, environment, variability, and untested data distributions; do not present estimated cost as observed latency.
