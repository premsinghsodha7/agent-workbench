---
name: ci-diagnosis
description: Diagnose a slow, queued, cancelled, or failed continuous integration check using current run evidence.
---

# CI diagnosis

Identify the exact commit, event, workflow attempt, required checks, and job states. Distinguish time waiting for a runner from execution time; inspect runner assignment, timestamps, steps, logs, and provider status where available. A queued job has not passed, and an earlier run does not prove the current commit is green.

Reproduce failures locally where practical. Explain the evidence and remaining uncertainty before choosing a focused fix; avoid removing required checks or platform coverage merely to make a run green. Retry only when appropriate and within authorization. Check the resulting workflow on the exact new commit and report pending, skipped, or cancelled jobs accurately.
