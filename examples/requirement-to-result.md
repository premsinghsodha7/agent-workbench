# From requirement to reviewed result

This example pairs a concrete Python studio team with the workbench's portable instructions. It illustrates a workflow, not a claim that every host, model, plugin, or library has the same tools or delegation capabilities.

## 1. Write the task

```text
Plan an offline-first notes search feature. Content must stay on the device.
Deliver options and tradeoffs, an implementation outline, test cases, and open
questions. Separate verified facts from assumptions.
```

Adapt the goal, inputs, constraints, and acceptance criteria to your project. Share only information you are authorized to send to the configured provider.

## 2. Preview a team

From the Workbench checkout:

```sh
python3 studio.py --dry-run --config configs/office-team.json \
  "Plan an offline-first notes search feature"
```

The preview shows a project manager, architect, engineer, quality engineer, and the fixed coordinator. It makes no model request. To run a live task, install dependencies and configure an API key as described in the [runtime guide](../docs/runtime.md). API calls can incur charges.

## 3. Customize responsibilities

Copy `configs/office-team.json` to a new JSON file and change its role and skill names to valid names in the [role catalog](../roles/README.md) and [skill catalog](../skills/README.md). A configuration accepts one to eight unique specialist roles; the runtime adds its coordinator. For nontechnical work, select relevant roles and skills such as researcher with source-research or operations-specialist with process-design.

The default run has no tools. Selected project files, narrow edits, and a fixed unittest command can be enabled explicitly as described in the runtime guide. The unittest command executes project code with your OS user's permissions and is **not sandboxed**. When edits or tests are enabled, the software engineer runs before the remaining specialists; otherwise specialists can run concurrently. A selected tool does not guarantee the model uses it.

## 4. Review the output

Read the individual specialist reports and coordinator synthesis. Inspect actual tool notices, any project diff, and independently run relevant checks. Specialist reports can be mistaken or conflict; the coordinator does not have direct access to project files or test logs. Record what was verified and what remains unknown before a person approves consequential actions.

## 5. Use another host or integration

The same role and skill files can be supplied to an assistant that can read them, or pasted or attached to a chat. Roles do not automatically spawn agents. Host discovery, delegation, plugin access, and permissions vary; the optional Python studio uses the OpenAI Agents SDK and is not a universal plugin adapter. Read [agent setup](../docs/AGENT-SETUP.md) and [plugin guidance](../docs/PLUGINS.md) before enabling host integrations.
