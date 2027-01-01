---
name: performance-investigation
description: Investigate a measured performance problem with reproducible benchmarks and correctness checks.
---

# Performance Investigation

Define the user-visible symptom, target scenario, baseline, environment, and metric (including units and sample size). Confirm the workload and measurement method before changing code; account for warm-up, caching, concurrency, and noise as relevant. Avoid inventing a target or reporting estimates as measurements.

Profile or narrow the bottleneck using appropriate tools. Form a testable hypothesis and change one meaningful factor at a time. Preserve functionality and compare outputs or other correctness properties before accepting a speedup. Protect real user data when capturing traces.

Repeat comparable measurements and report the distribution or variability, test conditions, functional checks, tradeoffs, and what remains unmeasured. Do not extrapolate a microbenchmark to production performance without evidence.
