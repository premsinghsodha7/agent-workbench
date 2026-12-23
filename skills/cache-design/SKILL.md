---
name: cache-design
description: Design or review a cache for a specific workload and consistency requirement.
---

# Cache Design

Identify the source of truth, cached value, key and scope, callers, workload, data sensitivity, and acceptable staleness. Establish the behavior when data or permissions change and distinguish measured traffic from assumptions.

Choose a cache boundary and invalidation approach that fits the actual consistency and availability needs. Consider expiration, concurrent refresh, eviction, error handling, memory limits, tenant isolation, and sensitive data where relevant. If a stale result can cause harm, define a safe fallback rather than assuming a time-to-live guarantees freshness.

Test hits, misses, updates or invalidation, expiry, and dependency failures as applicable, including concurrent access where material. Report what was measured, correctness risks, and untested conditions; do not claim a performance gain without comparable measurements.
