---
name: software-test-strategy
description: Choose and implement a proportionate test strategy for a software change.
---

# Software Test Strategy

Identify the changed behaviors, risk, users, dependencies, and existing test conventions. Choose a small set of tests that can detect meaningful regressions, including boundary and failure cases when relevant. Prefer observable behavior over assertions that reproduce implementation details.

Select the appropriate unit, integration, contract, end-to-end, accessibility, or manual checks for each risk. Use deterministic fixtures and avoid real secrets, live production state, or network access unless explicitly needed and authorized.

Run the chosen checks and report exact commands, results, environment, and uncovered risks. A mock-only test cannot establish that a real external integration works; a skipped or empty suite is not a pass.
