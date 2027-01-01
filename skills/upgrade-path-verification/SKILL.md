---
name: upgrade-path-verification
description: Verify a software upgrade path from an existing installation, including persisted state.
---

# Upgrade Path Verification

Identify the supported starting and target versions, platform, installation method, configuration, and persisted data. Inspect migration and compatibility guidance and determine whether intermediate versions or backup and recovery steps are needed.

Prepare representative test data and preserve a baseline. Exercise the actual upgrade process in an isolated environment when available, including migration, restart, and critical user journeys. Do not modify a production installation or real user data without authorization.

Check retained data, settings, backward compatibility where promised, and failure recovery or roll-forward where feasible. Report the precise versions and environments tested, observed results, untested starting states, and any rollback limitations.
