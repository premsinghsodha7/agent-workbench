---
name: consumer-contract-testing
description: Design and run consumer-provider contract checks for a service integration.
---

# Consumer Contract Testing

Identify the producer, consumers, contract source, protocol, supported versions, and the deployment sequence. Identify interactions that matter to actual consumers, including error and optional-field behavior; do not treat a shared schema alone as proof of runtime compatibility.

Choose checks that validate representative consumer expectations against provider behavior. Use synthetic data, deterministic fixtures, and existing project tooling. Account for version skew and backward compatibility; avoid making live calls or mutating third-party systems without authorization.

Run the available checks and report the consumer and provider versions, cases covered, and which interactions or environments were not verified. Distinguish a simulated provider check from an end-to-end integration test.
