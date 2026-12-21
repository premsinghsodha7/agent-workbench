---
name: plugin-evaluation
description: Evaluate a proposed agent plugin or integration before enabling it in a host.
---

# Plugin evaluation

Identify the actual host, plugin source and version, ownership, license, installation steps, tool permissions, data flows, and network or credential access. Inspect manifests, scripts, hooks, and transitive dependencies before recommending execution; a catalog entry or skill file does not establish that a plugin is installed or safe.

Compare capabilities against the user's task and choose the least access needed. Record verified compatibility separately from assumptions and untested behavior. Prefer reversible, project-scoped setup when supported, and provide an uninstall or disable path. Do not execute plugin code, expose credentials, or authorize external actions without the necessary permission.

Deliver a brief decision, evidence, permissions requested, unresolved risks, and a concrete verification plan. When the host cannot support the integration, say so and provide a supported manual alternative.
