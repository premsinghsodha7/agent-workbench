---
name: task-decomposition
description: Split a complex goal into scoped tasks with dependencies, ownership, and verification.
---

# Task decomposition

**When:** A goal has multiple deliverables, uncertain ownership, or work that could run in parallel.

**Approach:** Establish the outcome and acceptance criteria. Separate independent work from dependencies; define a single owner, input, output, file or data boundary, and check for each item. Identify decisions that block execution. Avoid parallel writes to the same files and choose sequential work when coordination would cost more than it saves.

**Output:** A small task map with dependencies, evidence expected, risks, and open questions. The map is a proposal; it does not start agents or assign people.
