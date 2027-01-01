---
name: error-handling-design
description: Design or review error handling for a specific software workflow.
---

# Error Handling Design

Trace failure sources, callers, and user-visible outcomes using the actual code and contracts. Distinguish validation failures, transient dependency errors, and unexpected faults; preserve existing compatibility.

Choose appropriate recovery, bounded retries, timeouts, and safe messages where relevant. Avoid exposing secrets or internal details to users. Verify representative failure and recovery cases, and report which external integrations were simulated.
