---
name: capacity-planning
description: Estimate and validate service capacity against an explicit workload and resource budget.
---

# Capacity Planning

Define the workload, critical user journey, bottleneck candidates, target environment, resource constraints, and baseline metrics. Use observed traffic or clearly labeled scenarios; do not invent production traffic, targets, or costs.

Choose a proportionate modeling or test approach. Identify expected concurrency, resource ceilings, external service quotas, scaling behavior, and failure or recovery conditions. Run load tests only in authorized environments and within agreed limits; avoid affecting shared or production systems.

Compare measurements with the scenario and report throughput, latency distribution, resource usage, error rate, variability, and test conditions where measured. State the limits of extrapolation and practical next actions.
