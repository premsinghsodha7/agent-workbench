---
name: event-driven-delivery
description: Design or implement an event-driven workflow with clear delivery and recovery semantics.
---

# Event Driven Delivery

Map producers, consumers, event schemas, transport, ownership, and the business operation each event represents. Determine ordering and delivery guarantees from the actual infrastructure rather than assuming exactly-once delivery.

Plan for duplicate or delayed events, idempotent processing, schema evolution, poison messages, retries, observability, and sensitive payloads where relevant. Define how partial side effects are detected and recovered; avoid publishing real events without authorization.

Test representative delivery, duplicate, failure, and compatibility cases using available fixtures or a safe test environment. State which transport guarantees and live integrations were not verified.
