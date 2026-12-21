---
name: deployment-recovery
description: Prepare a deployment recovery plan that accounts for application and data compatibility.
---

# Deployment Recovery

Inspect the release sequence, deployment mechanism, health signals, dependencies, traffic routing, and database changes. Identify observable conditions for halting or reversing a rollout and the authorized decision maker if known.

Choose rollback or roll-forward based on actual compatibility and reversibility. Include concrete verification steps, data and side-effect limitations, and a recovery communication path. Never assume restoring an old application version reverses a migration or external transaction.

Exercise the plan in a suitable non-production environment if available and permitted. Report what was actually tested, any time estimates measured, and remaining unknowns. Do not deploy or execute recovery in production without authorization.
