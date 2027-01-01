---
name: release-artifact-verification
description: Verify that a release artifact corresponds to its intended source and build.
---

# Release Artifact Verification

Identify the intended version, source revision, build workflow, artifacts, and expected provenance from the project records. Inspect available checksums and build metadata without exposing credentials.

Compare the artifact with the intended source and release configuration using available trusted tools. Report what was actually verified, missing provenance, and mismatches; do not publish or deploy an artifact without authorization.
