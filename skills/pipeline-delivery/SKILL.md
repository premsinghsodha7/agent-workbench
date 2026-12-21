---
name: pipeline-delivery
description: Create or refine a CI/CD pipeline with trustworthy checks and controlled deployment permissions.
---

# Pipeline Delivery

Identify the relevant repository workflows, branch protections, required checks, supported platforms, and deployment targets. Trace the triggering events to avoid duplicate or missing runs. Pin or constrain dependencies according to project policy and grant only required permissions.

Add or adjust checks that verify the requested change, preserving required coverage. Keep credentials out of logs and artifacts, treat untrusted pull-request input carefully, and separate verification from deployments. Do not publish, deploy, or change protections without authorization.

Validate workflow syntax where tooling permits and inspect an actual run on the relevant commit when available. Report skipped jobs, required-check names, and any environment that was not exercised.
