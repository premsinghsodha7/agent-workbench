# Agent Workbench Studio

A local-first early product for building a workplace of text-only roles, connecting their outputs, routing tasks to user-chosen models, and retaining editable lessons. It is a separate product from AgentPilot and the existing Workbench Python runtime.

## Start the companion

Requires Python 3.10+. Run from the repository root:

```sh
python3 agent-workbench-studio/server.py
```

The browser opens a private loopback URL. The local interface works without a hosted site. To use the GitHub Pages interface, choose **Copy companion link** in the local interface and paste it into the hosted page's **Connect companion** field. This link is a session credential: anyone who has it and access to your computer can control that local session. Do not share it. The hosted page is authorized by exact origin; arbitrary sites cannot connect. Browser local-network permissions or restrictions may prevent the connection. The hosted UI requires this companion and is not a multi-user cloud backend.

## Models and credentials

OpenAI and Anthropic keys can be entered in the UI for the current server session, or provided as `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` environment variables before launch. UI-entered keys are sent over loopback to the companion and held in process memory, never intentionally logged or saved. Disconnect clears the selected provider's session key for future requests; an in-flight request may continue, and Python cannot guarantee secure memory erasure. An environment key remains available as a fallback until the server stops. The hosted page, browser process, extensions and a compromised local account are not secret vaults.

AWS Bedrock uses the local AWS credential chain and configured region, not the UI key field. Install the optional dependency in your own environment:

```sh
python3 -m pip install -r agent-workbench-studio/requirements-bedrock.txt
```

Configure AWS credentials and permissions separately, then choose the AWS region in the UI. AWS's credential chain can invoke credential processes defined in local configuration. **Fetch available models** calls the selected provider's model-listing API; Anthropic is limited to the first 100 entries, and Bedrock lists text-output foundation models, not every inference profile. A listing does not prove that a model supports this app's text endpoint or that the account has inference access. Bedrock uses Converse; users may enter a compatible inference profile ID manually. Live provider and AWS account behavior have not been verified.

Choose standard and optional complex model IDs. A visible keyword/length heuristic chooses between them based on the task; this does not assess true task difficulty, model quality, cost, or capabilities. The chosen provider and model are shown before confirmation. Calls may incur charges.

## Workplace and learning

Create roles from editable templates or from scratch. For each role, select the other role outputs it should receive. Independent branches and joins run in dependency order, one model call at a time. Cycles are rejected before consent; a failure stops remaining calls. Each role receives the task, your learning notes and selected predecessor outputs. The diagram is a summary; the checkboxes edit connections. No model is executed until the user confirms the run.

Add review feedback to the editable learning notes and save the workspace to reuse it. This is transparent, user-authored context, not model training, autonomous research, or automatic modification of roles. Model output is untrusted and can be wrong. Role/skill templates are instructions, not verified capabilities or security controls. There is no plugin installation, file access, browser automation, shell access, autonomous actions or AgentPilot integration in this slice.

## Storage and limits

Save stores one workspace unencrypted at `~/.agent-workbench-studio/workspace.json`; **Load saved** restores it after restart. Saving replaces the prior workspace; Unix files and directory are owner-restricted, and replacement is atomic. The server refuses an existing workspace directory that is not private or owned by the current user. Clear deletes the file but not backups or snapshots. Export/import files are also unencrypted. Do not put credentials or unauthorized data in task, learning or role fields. Outputs remain in the active tab only. Model inputs are sent to the selected provider. There is no cancellation for an in-flight request; prior calls may have incurred charges after failure.

The companion binds loopback, checks host, origin and a random session token, and is intended for one local user. It is not a hosted multi-user service and does not protect a compromised device or browser. Refreshing the local URL loses the session token; restart the server for a new one. Treat private links and browser history accordingly.

## Check

```sh
python3 -m unittest discover -s agent-workbench-studio/tests -v
node --test agent-workbench-studio/tests/test_workflow.cjs
```

Tests use temporary files, loopback HTTP and mocked providers with synthetic keys. They do not establish live provider compatibility. References: [OpenAI model list](https://developers.openai.com/api/reference/resources/models/methods/list), [Anthropic model list](https://platform.claude.com/docs/en/api/models/list), [Anthropic Messages](https://platform.claude.com/docs/en/api/messages/create), [AWS Bedrock Converse](https://docs.aws.amazon.com/boto3/latest/reference/services/bedrock-runtime/client/converse.html).

## Proposed AgentPilot boundary

No integration is implemented. A future adapter must preserve AgentPilot's action-by-action approvals, pass no credentials, and distinguish user-reviewed outcomes from model claims. Agree a versioned contract before implementing it.
