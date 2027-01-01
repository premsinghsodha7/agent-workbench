---
name: infrastructure-change
description: Plan or implement an infrastructure-as-code change with reviewable impact and recovery.
---

# Infrastructure Change

Identify the target environment, managed resources, state ownership, dependencies, cost and availability constraints, and existing infrastructure conventions. Inspect proposed changes and their effect on access, networking, persistence, and sensitive configuration.

Prepare the smallest change and a reviewable plan or diff using the project's tools; avoid exposing secrets in state, output, or logs. Identify replacement, deletion, drift, blast radius, rollback or recovery limitations, and any prerequisite approvals. Never apply a production plan merely because it was generated.

Run offline validation and tests where available. If an authorized apply is performed, verify the actual target resources and health afterward; otherwise clearly report that the result is a plan, not a deployed change.
