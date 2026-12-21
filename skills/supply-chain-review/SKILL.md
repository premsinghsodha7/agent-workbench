---
name: supply-chain-review
description: Review software dependencies and build inputs for provenance, licensing, and defensive supply-chain risks.
---

# Supply Chain Review

Inventory the relevant direct dependencies, build actions, scripts, and lockfiles; identify versions, origin, maintainers, and the actual path by which each input enters the build. Review available license and advisory information without treating popularity or a scan alone as proof of safety.

Prioritize concrete risks based on exposure and the affected version. Consider reproducibility, integrity checks, dependency pinning, permissions, and update or replacement options within project conventions. Do not execute an unreviewed install script or disclose credentials while investigating.

Document sources and retrieval dates where freshness matters, affected components, proposed actions, unresolved licenses or advisories, and checks actually performed. Separate an unverified alert from a confirmed vulnerable deployment.
