---
name: third-party-integration
description: Implement or review an external service integration with clear contracts and failure handling.
---

# Third Party Integration

Identify the service, environment, authoritative API documentation, required permissions, data exchanged, quotas, and the existing adapter or client. Check supported versions and secrets handling; do not put credentials in source, logs, or browser-delivered code.

Implement the smallest change consistent with existing conventions. Consider timeouts, retry limits and backoff, idempotency, partial failures, webhooks, and rate limits where relevant. Avoid retries that can duplicate a non-idempotent action. Handle untrusted responses and minimize shared data.

Use deterministic contract or fixture tests for normal and failure cases. If an authorized test environment is available, verify a representative real interaction without triggering unintended external effects. Report which behaviors were simulated and which were verified live.
