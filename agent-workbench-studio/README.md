# Agent Workbench Studio

An independent, single-user local prototype for assembling text-only roles and running a sequential workflow. This directory does not modify AgentPilot or the existing Workbench Python runtime.

## Start

Requires Python 3.10+ and an OpenAI API key with model access. In a private terminal, use your secret manager to set `OPENAI_API_KEY` in the environment, then run:

```sh
python3 agent-workbench-studio/server.py
```

The browser opens a private loopback URL; keep it private. You can connect a key using the password field in the UI; it is sent over loopback to the local server and held in process memory for the active server session. The field is cleared after connection, and the server does not deliberately log or save the key. Disconnect clears the session key for future requests; in-flight requests may continue, and memory may not be securely erased. A key configured in `OPENAI_API_KEY` is used as a fallback after disconnect; stop the server and clear your shell environment separately to remove that access. A connected session key takes precedence. Environment variables, browser processes and a compromised local account are not secure vaults. Avoid putting a key directly in a command or shell history. No API key is needed to arrange a workflow.

Enter a model ID, create roles with responsibilities and skill instructions, arrange them with the arrows, and enter a task. Run asks for consent before sending task and role instructions to OpenAI; subsequent steps also receive the immediately previous response. Requests may incur charges. Each successful output is displayed as untrusted text. A failure stops later steps; completed calls may have incurred charges. Completion means text was returned, not that its claims are true.

## Storage and boundaries

Save stores one workspace unencrypted at `~/.agent-workbench-studio/workspace.json`, and Load saved restores it after restarting the server. Saving replaces the previous saved workspace; it uses an atomic replacement and, on Unix, a private directory and file. The server refuses an existing workspace directory that is not private or owned by the current user. Clear saved deletes the file but not backups, filesystem snapshots or current fields. Export/import remains available; exports are also unencrypted. Workspace fields may themselves contain sensitive text; do not put credentials or unauthorized data in them. Run outputs are held in the current tab only.

Only OpenAI Chat Completions is implemented. There are no tools, file access for models, browser automation, automatic actions, multi-user accounts, scheduling, durable key storage, execution sandbox, or AgentPilot integration. Roles and skills are instructions, not security controls. Model input and outputs may contain prompt injection; no model output is executed. There is no cancellation of an in-flight provider request. A refresh loses the private session URL; restart the server to open a new one. The loopback server checks a random session token, origin and host, but is not designed for shared machines, remote deployment or a compromised local account. The private URL is a credential for the local session; do not share it.

## Check

```sh
python3 -m unittest discover -s agent-workbench-studio/tests -v
node --test agent-workbench-studio/tests/test_workflow.cjs
```

The Python tests bind an ephemeral loopback port, use temporary workspace directories and mock the provider with a synthetic key. No real key or external provider request is used. The JavaScript tests cover validation, consent decision, order, handoffs and failure. Browser and live provider behavior require separate verification.

## Proposed AgentPilot boundary

No integration is implemented. A future adapter should request a user-approved AgentPilot session with a task and explicit host allowlist; it should never transfer credentials, silently execute actions, or treat an agent claim as proof of completion. AgentPilot must remain responsible for its own action-by-action approvals and report an explicit user-reviewed result. Define versioned schemas and authorization with the AgentPilot owner before integration.

The existing Agent Workbench repository supplies inspiration for roles and skills, but no code or content has been copied. AgentPilot remains separate.
