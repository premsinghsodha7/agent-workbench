---
name: test-data-design
description: Design safe, representative test data for a software behavior or data workflow.
---

# Test Data Design

Identify the behavior, input schema, constraints, and expected results from the actual requirements or implementation. Select a small set of cases that exercises meaningful boundaries, invalid inputs, missing values, and state transitions where applicable. Include the expected outcome and reason for each case; do not invent business rules.

Prefer synthetic, deterministic fixtures with clearly documented setup and cleanup. Preserve referential integrity when a case requires it, and include deliberately inconsistent records only when testing that failure. Do not copy production personal data or credentials into fixtures. Follow the project's time-zone, locale, and randomness conventions.

Use the fixtures in the relevant tests when requested. Verify that expected cases actually run and report omitted data distributions, dependencies, and environments. Synthetic fixtures can expose bugs but do not prove representativeness of production data.
