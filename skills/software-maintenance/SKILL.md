---
name: software-maintenance
description: Refactor or remove software safely while preserving externally observable behavior.
---

# Software Maintenance

Identify the maintenance goal, current behavior, callers, configuration, data formats, and relevant ownership. Establish representative characterization checks before changing uncertain behavior; do not infer that unused-looking code has no external consumers.

Make the smallest coherent change, preserving public contracts unless a migration is requested. For removal, check feature flags, scripts, generated artifacts, stored data, and deployment dependencies. Avoid unrelated rewrites and retain required notices.

Run focused regression checks and inspect the resulting diff for unintended behavior changes. Report remaining unknown consumers, migration needs, and any behavior intentionally changed.
