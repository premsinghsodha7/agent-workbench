---
name: api-contract-review
description: Review or change an API contract for compatibility, errors, and consumer impact.
---

# Api Contract Review

Identify producers, consumers, protocol, authoritative schema, supported versions, and intended behavior. Compare the proposed contract to existing clients, including optional versus required fields, default values, pagination, authorization, idempotency, and error responses where relevant.

Flag changes that can break existing clients and propose an explicit migration or versioning approach. Preserve privacy in examples and avoid assuming that undocumented behavior is guaranteed. If the implementation changes, update the canonical contract and representative client or server checks together.

Verify with schema validation and representative success, error, and compatibility cases when tooling and access permit. Report the exact clients and environments checked, known gaps, and any release coordination needed.
