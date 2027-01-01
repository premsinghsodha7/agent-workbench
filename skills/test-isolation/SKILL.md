---
name: test-isolation
description: Improve test isolation when shared state causes unreliable or order-dependent results.
---

# Test Isolation

Identify shared files, environment variables, processes, databases, clocks, and external services used by the affected tests. Reproduce the problem with a bounded test sequence and record the environment and observations.

Use isolated temporary resources and deterministic setup and cleanup that preserves unrelated data. Verify affected tests alone and in a relevant suite; report which orderings and platforms were not exercised. Do not mask product failures with retries or delete shared resources without authorization.
