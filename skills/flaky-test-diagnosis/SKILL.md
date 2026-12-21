---
name: flaky-test-diagnosis
description: Investigate and reduce a nondeterministic test failure using reproducible evidence.
---

# Flaky Test Diagnosis

Record the failing test, exact revision, environment, observed failure frequency, and actual logs. Determine whether failures depend on order, timing, concurrency, external resources, test data, or shared state; do not assume a failure is flaky because a retry passed.

Reproduce in an isolated and authorized environment with a bounded number of runs. Identify the failing condition before changing assertions or increasing timeouts. Prefer deterministic synchronization and controlled dependencies; avoid concealing product defects or removing coverage to make CI green.

Run the focused test and relevant surrounding suite after a fix. Report sample size, failures observed before and after, remaining uncertainty, and any quarantined test with an owner or expiry only if actually assigned.
