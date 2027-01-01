---
name: incident-response
description: Investigate an active service incident and prepare a safe, evidence-based response.
---

# Incident Response

Identify affected users, symptoms, start time, severity, current owner, and what is unknown. Check available dashboards, logs, and recent changes within the authorized scope; distinguish observed signals from hypotheses. Avoid collecting unnecessary personal data or secrets.

Prioritize reversible containment and user impact. Before restarting services, changing production configuration, or communicating externally, follow the host's permissions and the incident owner's authorization. Record the action, time, expected effect, and rollback; do not treat a suggested action as executed.

Recheck the affected user journey and service indicators after each authorized intervention. Hand off a timeline, evidence, unresolved risks, next owner, and the next update time if agreed. After recovery, identify follow-up work without assigning blame or asserting an unconfirmed root cause.
