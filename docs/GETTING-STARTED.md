# Your first run

From zero to a useful result, one decision at a time. You can use the playbooks with an existing agent or run the optional Python studio.

```mermaid
flowchart LR
    A[Choose a task] --> B{Your starting point}
    B -->|I already use an agent| C[Give it the role and skill files]
    B -->|I want a team in Python| D[Run a dry run]
    C --> E[Review the evidence]
    D --> F[Set up the SDK and API key]
    F --> E
```

## Path A: Use your existing agent

For a project-scoped setup, follow the [agent setup guide](AGENT-SETUP.md) or the detailed [Codex workspace guide](CODEX-WORKSPACE.md).

Open Agent Workbench in an assistant that can read local files. If your assistant cannot access this repository, paste or attach the relevant files instead. Start with this prompt:

```text
Read AGENTS.md, roles/coordinator.md, roles/researcher.md,
skills/source-research/SKILL.md, and docs/teamwork.md.

Help me prepare a research plan for choosing an offline-first notes app
architecture. Identify the decision criteria, the questions to investigate,
and the sources we would need. Separate facts from assumptions.
Do not claim to have visited sources unless you actually did.
```

You can replace the researcher and research skill with any relevant [role](../roles/README.md) and [skill](../skills/README.md). A role describes a responsibility; it does not automatically create another agent. The host decides which files, tools, and delegation features are available.

### Using a different project

Keep Agent Workbench beside your project, or copy the specific instructions and skills you need into that project after checking existing project instructions and the applicable licenses. Tell the agent where the files are. Each host discovers instructions differently; see [platform guidance](STUDIO-GUIDE.md#5-use-the-workbench-with-your-agent). Do not overwrite an existing `AGENTS.md` without reviewing it.

## Path B: Run the Python studio

### 1. Clone and preview

```sh
git clone https://github.com/premsinghsodha7/agent-workbench.git
cd agent-workbench
python3 studio.py --dry-run --team software "Plan an offline notes search"
```

You should see `software-architect`, `software-engineer`, `quality-engineer`, and `coordinator`, followed by `No requests sent`. This is a local configuration check: it does not invoke agents or need an API key.

### 2. Install the runtime

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The studio uses the OpenAI Agents SDK, so a live run needs network access, an OpenAI API key, and model access. API usage can incur charges. Configure `OPENAI_API_KEY` using your preferred secret manager or environment setup; never put it in the repository or share it in an issue. ChatGPT sign-in and API credentials are separate.

### 3. Run a real team

```sh
python studio.py --team operations \
  "Draft an onboarding checklist for a small remote product team. State assumptions."
```

The studio runs three specialists, then a coordinator. Progress appears on stderr; specialist reports and synthesis appear on stdout. If a specialist fails, the run reports it and exits nonzero. The model receives the task and role/skill instructions, so only provide information you are authorized to share.

> The default team has no browsing, filesystem, editing, or command tools. A research agent can propose a research plan; it cannot verify a current source without being given evidence or access through an appropriate host.

### 4. Choose your own team

Try the existing review team:

```sh
python studio.py --dry-run --config configs/project-review.json "Review a project"
```

A team configuration is a JSON list of one to eight existing role and skill names. The coordinator is added by the runtime. See [the runtime guide](runtime.md#custom-team-and-project-access) for the format and validation rules.

### 5. Let a team read selected project files

This example reviews the workbench itself. A live run sends the selected file contents to the model provider when the tool is used.

```sh
python studio.py --config configs/project-review.json --project . \
  --allow-file studio.py --allow-file project_tools.py \
  "Read the allowed files and explain the project access boundaries. Cite the files."
```

Only files explicitly named with `--allow-file` are available to the file-reading tool. Do not select secrets, private files, or data you are not authorized to share. A successful run does not guarantee the model used the tool: check the tool notices and the report. Inspect findings independently.

### 6. Experiment with edits only when ready

The `software-engineer` can receive permission to edit existing, explicitly selected files. A separate option allows Python unittest discovery. Both are off by default. See the exact example and limitations in [opt-in editing and test execution](runtime.md#opt-in-editing-and-test-execution).

**The test command is not sandboxed.** Project tests can read, write, or access the network with your OS user's permissions, including outside the file allowlist. Use trusted project code and an appropriately isolated environment. Always inspect the diff and test result; a failed agent does not roll back edits.

## What next?

- **Build your team:** follow the [organization design walkthrough](STUDIO-GUIDE.md#3-design-your-organization).
- **See a complete example:** try [Android](../examples/android-feature.md), [research](../examples/research-report.md), or [operations](../examples/operations-process.md).
- **Investigate a problem:** use [troubleshooting](STUDIO-GUIDE.md#7-review-and-improve) and [runtime details](runtime.md).
- **Contribute:** read [CONTRIBUTING.md](../CONTRIBUTING.md).
