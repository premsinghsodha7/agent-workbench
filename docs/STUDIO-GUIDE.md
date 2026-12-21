# The Agent Workbench field guide

A practical guide to assembling an agent team, giving it useful context, and reviewing its work. You can use the workbench with an existing coding agent, with a chat assistant, or with the optional Python studio runtime.

**New here?** Follow the [step-by-step getting-started guide](GETTING-STARTED.md) for a copyable first run.

**Start here:** [Choose your path](#1-choose-your-path) · [Understand the building blocks](#2-understand-the-building-blocks) · [Design a team](#3-design-your-organization) · [Run a team](#4-run-the-python-studio) · [Use another agent](#5-use-the-workbench-with-your-agent) · [Worked examples](#6-worked-examples) · [Review and improve](#7-review-and-improve)

## 1. Choose your path

```mermaid
flowchart TD
    A[What do you want to do?] --> B{Where will work run?}
    B -->|Existing coding agent| C[Open the project and reference the workbench files]
    B -->|Chat assistant| D[Provide relevant instructions and documents in chat]
    B -->|Python program| E[Run the optional OpenAI Agents SDK studio]
    C --> F[Pick a role and skill]
    D --> F
    E --> G[Choose a built-in team or JSON configuration]
    F --> H[Give a clear task and permissions]
    G --> H
    H --> I[Inspect evidence and review the result]
```

| If you want to… | Start with | What you need |
| --- | --- | --- |
| Improve a task in your coding agent | [Agent setup](#5-use-the-workbench-with-your-agent) | An agent that can read files or accepts pasted context |
| Run a programmatic team | [Python studio](#4-run-the-python-studio) | Python, an OpenAI API key, model access, network |
| Organize writing or research | [Research organization](#example-b-a-research-brief) | Source material and an assistant or studio |
| Build a feature | [Software organization](#example-a-a-software-change) | A project, requirements, and permission to inspect it |
| Adapt it to your business | [Design an organization](#3-design-your-organization) | Outcomes, roles, review criteria, and owners |

> **Scope:** An organization here is a reusable way to organize work—not a company of autonomous employees. Role profiles are text instructions. The optional studio starts model-backed agents; it does not automatically deploy products, manage accounts, send messages, or run a business.

## 2. Understand the building blocks

```mermaid
flowchart LR
    U[Your goal and authority] --> A[Agent host or Python runtime]
    A --> I[Instructions: AGENTS.md]
    A --> R[Roles: responsibilities]
    A --> S[Skills: repeatable methods]
    A --> T[Tools: actions actually available]
    R --> W[Work and reports]
    S --> W
    T --> W
    W --> V[Verification and human review]
    V --> O[Accepted result or next iteration]
```

| Building block | Think of it as | Example in this repository |
| --- | --- | --- |
| Instruction | The working agreement | [AGENTS.md](../AGENTS.md) |
| Role | A responsibility and perspective | [Software engineer](../roles/software-engineer.md) |
| Skill | A focused method used when relevant | [Verification](../skills/verification/SKILL.md) |
| Tool | An action the host actually permits | Read an allowlisted file |
| Team | A set of roles coordinated for a task | [Implementation team](../configs/implementation.json) |
| Artifact | A durable input or output | [Task brief](../templates/task-brief.md) |
| Coordinator | The agent or person that combines and checks work | [Coordinator profile](../roles/coordinator.md) |

A role is not automatically a separate process. A skill is not automatically installed or executed. An instruction does not enforce a permission. Whether an agent can browse, edit, run a command, or delegate depends on the actual host and its permissions.

### The work cycle

```mermaid
flowchart LR
    A[Understand] --> B[Plan]
    B --> C[Do the work]
    C --> D[Verify]
    D --> E{Meets the goal?}
    E -->|No| B
    E -->|Yes| F[Review and hand off]
```

For a small task, one agent can do all six steps. For larger tasks, assign independent parts to different agents and keep one coordinator responsible for integration.

## 3. Design your organization

Start with the work you need done, not the number of agents you can create.

1. **Define the outcome:** What should exist or change? Who is it for?
2. **List constraints:** Deadline, source of truth, budget, privacy, approved tools, and actions requiring a person.
3. **Choose a coordinator:** Give one person or agent responsibility for scope, integration, and the final report.
4. **Add only useful specialists:** Pick roles from the [catalog](../roles/README.md) and methods from the [skills index](../skills/README.md).
5. **Assign ownership:** Specify inputs, deliverables, allowed files or data, dependencies, and verification for each role.
6. **Choose a workflow:** Parallel for independent research or reviews; sequential for dependencies; single writer when edits overlap.
7. **Review evidence:** Check outputs against acceptance criteria. Record what was actually tested and what remains unknown.

### Example organization map

```mermaid
flowchart TB
    P[Person: sets goal and approves consequential actions] --> C[Coordinator: owns scope and integration]
    C --> PM[Product: requirements and priorities]
    C --> R[Research: sources and uncertainty]
    C --> E[Engineer: implementation]
    C --> Q[Quality: verification]
    C --> W[Writer: clear communication]
    PM --> C
    R --> C
    E --> Q
    Q --> C
    W --> C
    C --> P
```

This is a pattern, not a requirement to start five agents. Combine roles for a small task. For independent workers, use [the worker report](../templates/worker-report.md); for persistent decisions, use [the decision template](../templates/decision.md).

### Task brief you can copy

```text
Outcome: [What should exist or change?]
Audience: [Who will use the result?]
Context: [Relevant files, source material, and current behavior]
Acceptance criteria: [Observable results]
Constraints: [Time, data, technologies, and non-goals]
Permissions: [Allowed reads, edits, commands, and approval points]
Verification: [How to check the result]
Deliverable: [What should be returned and where?]
```

## 4. Run the Python studio

This is the executable part of the repository. It uses the OpenAI Agents SDK with an OpenAI API key and a selected available OpenAI model. The repository's portable text can be used elsewhere; **other providers are not configured or validated by this runtime**. API calls can incur charges and send provided context to the model provider.

### Start without a key

```sh
git clone https://github.com/premsinghsodha7/agent-workbench.git
cd agent-workbench
python3 studio.py --dry-run --team software "Plan an offline notes search"
```

A dry run validates selected local profiles and prints the plan. It does not call a model, perform the task, test authentication, or confirm provider access.

### Run a real team

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Set OPENAI_API_KEY securely in your environment before running.
python studio.py --team research "Outline a research plan for offline-first apps"
```

Use a secret manager; do not commit a key or paste it into a public issue. A research team without a browsing tool can create a research plan, but cannot fetch or verify current sources. The runtime guide covers [configuration, permissions, and limitations](runtime.md).

### Configure your own team

Create a JSON file like the included [project review team](../configs/project-review.json):

```json
{
  "agents": [
    {"role": "researcher", "skill": "source-research"},
    {"role": "writer-editor", "skill": "writing-editing"}
  ]
}
```

Run `python studio.py --config path/to/team.json "Your task"`. Choose existing role names from `roles/` and skill names from `skills/` or the registered [community skills](skill-ecosystem.md#use-selected-skills-with-the-python-studio); roles must be unique and the list must contain one to eight entries. The coordinator is provided by the runtime and is not configured by this JSON. Adding a role file does not create a new tool or grant access to data.

### What actually happens

```mermaid
sequenceDiagram
    participant U as User
    participant S as Studio CLI
    participant E as Engineer (optional writer)
    participant R as Other specialists
    participant C as Coordinator
    U->>S: Task, team, and explicit permissions
    alt Editing or unittest enabled and engineer selected
        S->>E: Run first with enabled tools
        E-->>S: Report and any allowed edits
    end
    S->>R: Run remaining specialists concurrently
    R-->>S: Reports or failures
    S->>C: Task and specialist reports
    C-->>S: Synthesis (no project tools)
    S-->>U: Reports, synthesis, exit status
```

If every specialist fails, the coordinator is skipped. A partial specialist failure produces a nonzero exit code even if synthesis succeeds. Coordinator failure preserves specialist reports. The coordinator reads reports, not project files, and its claims still need review. When editing is enabled, an engineer failure does **not** roll back changes.

### Project permissions at a glance

```mermaid
flowchart TD
    T[Task] --> D{Project tools explicitly enabled?}
    D -->|No| N[No project file tools]
    D -->|Read only| R[Only allowlisted UTF-8 files up to 64 KiB]
    D -->|Editing| W[Engineer may replace text in explicitly editable files]
    D -->|Unittest| X[Engineer may run fixed Python unittest discovery]
    X --> Z[Project test code runs with OS user permissions]
    W --> V[Inspect diff and verify]
    Z --> V
```

**The unittest command is not sandboxed.** It can execute project code with the operating-system user's access, including network and files outside the edit allowlist. The timeout is not process isolation. Use trusted code and an isolated environment with suitable OS controls. Read [the full runtime guide](runtime.md) before enabling it. Never allowlist secrets or data you cannot share with the model provider.

## 5. Use the workbench with your agent

The paths in this section describe each product's own discovery conventions. Workbench's files live in `roles/` and `skills/`; **they are not automatically installed in another tool**. The least-assumptive path is to open this repository in an agent that can read it, or provide the relevant files as context, and explicitly ask the agent to follow them.

| Host | Practical starting point | Important distinction |
| --- | --- | --- |
| **OpenAI Codex** | Open the workbench or target project. Ask Codex to read `AGENTS.md`, the desired role and skill. Codex recognizes `AGENTS.md`; repo-local skills can live in `.agents/skills/`. [Codex guidance](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex), [skills example](https://developers.openai.com/blog/skills-agents-sdk) | Codex is a host; it is separate from this repository's API-key-based Python runtime. |
| **ChatGPT or another chat** | Supply or attach the relevant instructions, task brief, and source material, then use the prompt below. | A chat cannot access local files or run tools unless its actual environment provides that access. |
| **Claude Code** | Ask Claude to read the workbench files explicitly. For persistent project guidance and native skills, follow [Claude Code's extension guide](https://code.claude.com/docs/en/features-overview) and [skills guide](https://code.claude.com/docs/en/skills). | `CLAUDE.md` and Claude skill discovery are host-specific. Copying files here does not register them. |
| **Gemini CLI** | Ask it to read the files, or adapt instructions to `GEMINI.md` and install or link skills according to the [Gemini CLI guide](https://geminicli.com/docs/cli/creating-skills/). | Gemini CLI's context and skills locations differ from this repo's layout. |
| **Google Antigravity** | Ask the agent to read the files. For native discovery, consult [rules](https://antigravity.google/docs/rules/) and [skills](https://antigravity.google/docs/skills/) documentation for your surface. | Its workspace conventions and permissions are controlled by Antigravity, not the Python studio. |
| **DeepSeek or another model** | Use a host that supports that model and supply relevant role, skill, and task text. | A model is not an agent host; tools, delegation, and file access depend on the host. This studio does not currently configure or validate a DeepSeek backend. |

Review any copied skill and its bundled scripts and license first. Agent products evolve; check their current documentation for installation, precedence, supported models, and privacy settings. The [third-party inventory](../THIRD_PARTY.md) records the licenses of vendored skills.

### A portable prompt

```text
Read the applicable project instructions and these workbench files:
- roles/coordinator.md
- roles/[specialist].md
- skills/[relevant-skill]/SKILL.md
- docs/teamwork.md

Goal: [your desired outcome]
Context: [files or source material the host can actually access]
Acceptance criteria: [observable requirements]
Permissions: [what you may read, edit, or execute; when to ask]

Use the smallest useful team if this host supports and permits delegation;
otherwise perform the roles sequentially. Report actual evidence, failures,
and unverified work. Ask before external or consequential actions.
```

Replace bracketed fields. If using a chat without file access, paste or attach the actual contents instead of assuming it can read paths.

## 6. Worked examples

### Example A: a software change

**Goal:** Add offline search to a notes screen while preserving stored notes.

```mermaid
flowchart LR
    A[Product: acceptance criteria] --> B[Engineer: inspect and implement]
    B --> C[Quality: test behavior]
    B --> D[UX: review accessibility]
    C --> E[Coordinator: reconcile evidence]
    D --> E
```

- **Inputs:** Existing source, supported platforms, current tests, expected matching behavior.
- **Suggested roles:** Product manager, software or mobile engineer, quality engineer, UX designer.
- **Permissions:** Read relevant files; edit only agreed scope; run relevant checks; ask before release.
- **Acceptance:** Search behavior, empty states, data preservation, and accessibility are evaluated using the project's actual requirements.
- **Delivery:** Diff, actual test results, device or accessibility gaps, and next decisions.

See [Android feature example](../examples/android-feature.md) and [task brief](../templates/task-brief.md).

### Example B: a research brief

**Goal:** Compare three options for a decision using current, traceable sources.

```mermaid
flowchart LR
    A[Decision and criteria] --> B[Research: find sources]
    A --> C[Analyst: comparison framework]
    B --> D[Writer: draft]
    C --> D
    D --> E[Coordinator: verify claims and gaps]
```

- **Inputs:** Decision, budget, evaluation criteria, date, and permitted data.
- **Suggested roles:** Researcher, data analyst, writer-editor, coordinator.
- **Evidence:** Link primary sources where possible; label estimates and unresolved conflicts.
- **Constraint:** The Python studio has no web tool. Use a host with authorized browsing or provide the sources yourself.

See [research example](../examples/research-report.md).

### Example C: an operations process

**Goal:** Create a repeatable team onboarding checklist.

- **Roles:** Operations specialist maps the process; project manager identifies owners and dependencies; writer edits the checklist; coordinator checks completeness.
- **Inputs:** Approved process, stakeholders, timing, and applicable policies.
- **Verification:** Walk through a hypothetical new joiner and confirm each handoff and exception has an owner.
- **Boundary:** A draft checklist does not create accounts, send invitations, or represent approvals.

See [operations example](../examples/operations-process.md), [product launch](../examples/product-launch.md), and [learning plan](../examples/learning-plan.md).

## 7. Review and improve

```mermaid
flowchart TD
    A[Agent output] --> B{Evidence matches claims?}
    B -->|No| C[Request clarification or rerun a check]
    B -->|Yes| D{Acceptance criteria met?}
    D -->|No| E[Revise scope or implementation]
    D -->|Yes| F{External or consequential action?}
    F -->|Yes| G[Obtain required approval]
    F -->|No| H[Accept and document]
    G --> H
    C --> A
    E --> A
```

Review the **actual** output, source links, diff, and command results. Distinguish the agent's observation from its inference. A tool call, a passing unit test, and a model's confident answer prove different things. Record partial failures, missing data, unsupported claims, and untested platforms. Limit concurrency and costs; parallel work is useful only when tasks are independent enough to integrate.

### Troubleshooting

| Symptom | Check |
| --- | --- |
| Skill not discovered | Your host's skill path and version; otherwise reference the file directly. |
| `OPENAI_API_KEY` missing | Set it securely in the environment running the CLI; a ChatGPT login is separate. |
| Authentication failure | Verify the API key and provider access without printing or sharing the key. |
| Specialist failed | Read the report's exception type and status; the runtime deliberately omits raw provider messages. |
| Coordinator omitted | All specialists may have failed; inspect their reports. |
| File access denied | The path must be explicitly allowlisted, relative, existing, non-symlinked and within the documented size limit. |
| No edit or test occurred | Confirm the engineer role, explicit flags, and tool invocation notices; a model can still choose not to call a tool. |
| Results look convincing but are unsourced | Request evidence and verify it independently. A text-only agent cannot browse by default. |

## 8. Continue building

- [Role catalog](../roles/README.md) and [skills catalog](../skills/README.md)
- [Teamwork and delegation](teamwork.md) and [architecture](architecture.md)
- [Runtime setup and project tools](runtime.md)
- [Assurance, review, and independent checks](assurance.md)
- [Example workflows](../examples/) and [templates](../templates/)
- [Upstream projects](upstream.md) and [third-party licenses](../THIRD_PARTY.md)

The workbench is an evolving project. Current capabilities and limitations are documented above; integrations and permissions should be evaluated and tested for each real environment.
