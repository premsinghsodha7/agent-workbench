---
name: schema-evolution
description: Plan and validate a compatible evolution of a serialized data schema.
---

# Schema Evolution

Identify producers, consumers, authoritative schema, supported versions, and deployment order. Check actual serialization behavior for missing fields, unknown fields, defaults, and incompatible type changes.

Propose a migration and compatibility window grounded in supported clients. Test representative old and new payloads with synthetic data where tooling is available; report untested consumers and avoid claiming compatibility from schema inspection alone.
