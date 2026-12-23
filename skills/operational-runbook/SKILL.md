---
name: operational-runbook
description: Create or improve a service runbook for an actionable operational scenario.
---

# Operational Runbook

Identify the alert or symptom, affected service, intended operator, access prerequisites, and source-of-truth dashboards or documentation. Describe how to assess impact and distinguish the scenario from common alternatives using available signals. Use placeholders instead of credentials or sensitive identifiers.

Provide a short, ordered diagnostic and recovery path with expected observations, stopping conditions, escalation contacts only when known, and rollback or verification steps. Clearly mark actions that mutate state, access sensitive data, or require approval; do not execute them just because they appear in a runbook.

Validate commands or navigation in a safe environment when available and record the exact scope tested. Mark untested steps, uncertain owners, and stale links; a written runbook is not evidence that recovery has been exercised.
