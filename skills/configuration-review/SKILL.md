---
name: configuration-review
description: Review application configuration and secret handling across supported environments.
---

# Configuration Review

Identify the configuration sources, precedence, defaults, supported environments, and components that consume each affected setting. Trace how missing, malformed, or conflicting values are handled; do not inspect or print actual secret values unless strictly necessary and authorized.

Separate public configuration from secrets and verify how credentials enter the runtime, who can access them, and whether logs or client artifacts can expose them. Prefer the project's established secret manager and validation mechanisms. Avoid changing production settings or rotating credentials without authorization.

Test representative missing, invalid, and environment-specific cases using synthetic values. Report actual environments checked, unsafe defaults or ambiguous ownership, and any production behavior that remains unverified.
