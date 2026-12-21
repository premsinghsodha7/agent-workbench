# Agent Workbench Studio

An independent, single-user local prototype for assembling text-only roles and running a sequential workflow. This directory does not modify AgentPilot or the existing Workbench Python runtime.

## Start

Requires Python 3.10+ and an OpenAI API key with model access. In a private terminal, use your secret manager to set `OPENAI_API_KEY` in the environment, then run:

```sh
python3 agent-workbench-studio/server.py
```

The browser opens a private loopback URL; keep it private. Key entry in the UI is **not supported**. The server reads the environment variable on each request; it does not deliberately save or log the key. Stop the server with Ctrl-C to end that server's access, and clear the environment variable from your shell separately. Environment variables are not a secure vault and can be exposed to privileged local processes. Avoid putting a key directly in a command or shell history. No API key is needed to arrange a workflow.

Enter a model ID, create roles with responsibilities and skill instructions, arrange them with the arrows, and enter a task. Run asks for consent before sending task and role instructions to OpenAI; subsequent steps also receive the immediately previous response. Requests may incur charges. Each successful output is displayed as untrusted text. A failure stops later steps; completed calls may have incurred charges. Completion means text was returned, not that its claims are true.

## Storage and boundaries

Optional browser save contains the office, task, model and roles unencrypted, under the server's current loopback origin. The randomly chosen port changes on restart, so browser save is not a reliable way to restore a workspace after restart. Use export/import for a portable JSON file, and protect or delete it yourself. Exports are unencrypted and can contain all workspace text. Run outputs are held in the current tab only. Do not put secrets or unauthorized data in tasks or instructions. Browser storage is not a secret store and may be accessible to another local process that serves the same origin later.

Only OpenAI Chat Completions is implemented. There are no tools, file access for models, browser automation, automatic actions, multi-user accounts, scheduling, key management, execution sandbox, or AgentPilot integration. Roles and skills are instructions, not security controls. Model input and outputs may contain prompt injection; no model output is executed. There is no cancellation of an in-flight provider request. A refresh loses the private session URL; restart the server to open a new one. The loopback server checks a random session token, origin and host, but is not designed for shared machines, remote deployment or a compromised local account. The private URL is a credential for the local session; do not share it.

## Check

```sh
python3 -m unittest discover -s agent-workbench-studio/tests -v
node --test agent-workbench-studio/tests/test_workflow.cjs
```

The Python tests bind an ephemeral loopback port and mock the provider. No real key or network request is used. The JavaScript tests cover validation, consent decision, order, handoffs and failure. Browser and live provider behavior require separate verification.

## Proposed AgentPilot boundary

No integration is implemented. A future adapter should request a user-approved AgentPilot session with a task and explicit host allowlist; it should never transfer credentials, silently execute actions, or treat an agent claim as proof of completion. AgentPilot must remain responsible for its own action-by-action approvals and report an explicit user-reviewed result. Define versioned schemas and authorization with the AgentPilot owner before integration.

The existing Agent Workbench repository supplies inspiration for roles and skills, but no code or content has been copied. AgentPilot remains separate.
