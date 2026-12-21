---
name: backend-delivery
description: Implement a backend capability with reliable data handling and clear operational behavior.
---

# Backend Delivery

Inspect the existing service boundaries, data model, public contracts, configuration, and deployment constraints. Identify callers and distinguish trusted from untrusted inputs. Preserve existing framework and observability conventions.

Implement the scoped behavior with explicit validation, authorization, bounded resource use, and actionable errors appropriate to the service. Consider transactions, retries, idempotency, concurrency, and timeouts where the operation requires them. Avoid logging secrets or unnecessary personal data.

Exercise representative success and failure paths with suitable unit and integration checks, including dependencies where available. Describe any untested service integrations, migration needs, and rollback implications.
