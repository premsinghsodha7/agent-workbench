---
name: disaster-recovery-planning
description: Prepare and verify a recovery plan for a service or data store after a major failure.
---

# Disaster Recovery Planning

Identify critical services and data, dependencies, failure scenarios, recovery ownership if known, and existing backups or replicas. Record actual recovery objectives only when established; otherwise mark them as proposals needing a decision.

Document restoration sequence, access prerequisites, backup integrity, application and data compatibility, external side effects, and a communication path. Avoid exposing secrets and do not perform destructive restoration or affect production without explicit authorization.

Where permitted, test recovery using isolated resources and representative data, checking both restored integrity and a real user journey. Report measured recovery time and data loss only when observed; list untested scenarios and remaining gaps.
