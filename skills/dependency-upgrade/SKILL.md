---
name: dependency-upgrade
description: Plan and verify a dependency upgrade while preserving compatibility and rollback options.
---

# Dependency Upgrade

Identify current and target versions, direct and transitive constraints, supported platforms, and the actual reason for upgrading. Inspect the project's lockfile and authoritative release notes and migration guidance for the relevant version range. Record breaking changes and compatibility assumptions.

Choose the smallest coherent upgrade, keep unrelated changes out, and follow the existing package manager and lockfile conventions. Do not run unreviewed install scripts or alter production deployments merely because an upgrade was requested. Consider license and security implications when relevant.

Run focused unit, integration, and compatibility checks appropriate to the affected API and platforms. Report exact versions, changes, results, unresolved advisories, and a practical rollback. A passing dependency installation alone does not establish runtime compatibility.
