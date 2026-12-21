<div align="center">

<img src="docs/assets/workbench-cover.png" alt="Luminous shapes connected around a central workbench, representing a team of agents" width="100%">

# Agent Workbench

**A practical place to build your team of AI agents.**

Turn an outcome into a coordinated workflow with reusable roles, skills, and an optional multi-agent runtime.

[Get started](docs/GETTING-STARTED.md) · [How it works](#from-an-idea-to-a-team) · [Build a team](#build-your-team) · [Full guide](docs/STUDIO-GUIDE.md) · [Contribute](CONTRIBUTING.md)

[![CI](https://github.com/premsinghsodha7/agent-workbench/actions/workflows/ci.yml/badge.svg)](https://github.com/premsinghsodha7/agent-workbench/actions/workflows/ci.yml) [![MIT License](https://img.shields.io/badge/first--party-MIT-49b5a4)](LICENSE)

</div>

---

## From an idea to a team

You have a task: ship a feature, research a decision, draft a plan, or improve a process. Agent Workbench helps you give that work structure: choose the right responsibilities, provide useful context, define permissions, and review the result.

```mermaid
flowchart LR
    A[Your goal] --> B[Roles + skills]
    B --> C[Work within permissions]
    C --> D[Evidence + review]
    D --> E[Your decision]
```

**Use the playbooks with an agent you already have**, or run the optional Python studio to coordinate a model-backed team. Roles and skills are instructions, not running agents or security controls; your host supplies the actual tools and permissions.

## Your first two minutes

### Already using Codex, Claude Code, Gemini, Antigravity, or a chat assistant?

Open this repository in your agent, or provide the relevant files as context. For project-scoped Codex discovery, use the [Codex workspace guide](docs/CODEX-WORKSPACE.md). Try:

```text
Read AGENTS.md, roles/coordinator.md, roles/researcher.md,
and skills/source-research/SKILL.md.

Help me plan research for an offline-first notes app. Identify decision
criteria, open questions, and sources to check. Separate facts from assumptions.
```

Your agent needs actual file access or the files pasted into chat. Skill discovery and tool access vary by host. [See host guidance →](docs/STUDIO-GUIDE.md#5-use-the-workbench-with-your-agent)

### Want to see the Python team?

```sh
git clone https://github.com/premsinghsodha7/agent-workbench.git
cd agent-workbench
python3 studio.py --dry-run --team software "Plan an offline notes search"
```

You’ll see the selected specialists and coordinator. The dry run uses local files only; it **does not call a model**. [Go from preview to a real run →](docs/GETTING-STARTED.md#path-b-run-the-python-studio)

## Build your team

| You want to… | Start with | What you get |
| --- | --- | --- |
| Build software | [Android feature](examples/android-feature.md) | Product, engineering, quality, and accessibility perspectives |
| Make a decision | [Research brief](examples/research-report.md) | A sourced comparison and explicit unknowns |
| Design a repeatable process | [Operations process](examples/operations-process.md) | Steps, owners, handoffs, and exception handling |
| Learn something new | [Learning plan](examples/learning-plan.md) | Sequenced study, practice, and assessment |
| Assemble a custom team | [Role catalog](roles/README.md) + [skills](skills/README.md) | Responsibilities and methods matched to your task |

Start small. One agent can perform several roles; use parallel specialists when their work is independent and the host supports it. The [field guide](docs/STUDIO-GUIDE.md#3-design-your-organization) shows how to define the goal, ownership, evidence, and approval points.

## The optional studio runtime

```mermaid
flowchart LR
    A[Task + team] --> B[Specialists]
    B --> C[Coordinator]
    C --> D[Reports + your review]
```

The Python studio uses the **OpenAI Agents SDK**. A live run requires an OpenAI API key, model access, and network; usage can incur charges. Built-in teams cover software, research, and operations, and a JSON configuration can select one to eight specialists. By default, they have no project tools.

You can explicitly enable reads, narrow text edits, and a fixed Python unittest command. **That test command is not sandboxed:** project code can act with your OS user’s permissions, outside the edit allowlist. Use trusted code and proper isolation. Selected content may be sent to the model provider. [Read the runtime guide before enabling tools →](docs/runtime.md)

The portable playbooks can also be used with other agent hosts and models. This does **not** mean the Python runtime is configured or tested with every provider. [Compare supported paths →](docs/STUDIO-GUIDE.md#5-use-the-workbench-with-your-agent)

## Find your way around

| Explore | Purpose |
| --- | --- |
| [Getting started](docs/GETTING-STARTED.md) | A step-by-step path from preview to a real run |
| [Visual field guide](docs/STUDIO-GUIDE.md) | Architecture, team design, platform guidance, and examples |
| [Roles](roles/README.md) · [Skills](skills/README.md) | Reusable responsibilities and workflows |
| [Templates](templates/) · [Examples](examples/) | Task briefs, plans, handoffs, and recipes |
| [Runtime guide](docs/runtime.md) | Setup, configuration, tools, and limitations |
| [Agent setup](docs/AGENT-SETUP.md) | Install selected skills for supported agent hosts |
| [Learning from work](docs/LEARNING.md) | Opt-in local retrospectives and suggestions |
| [Community skill catalogs](docs/skill-ecosystem.md) | Search and use selected upstream skills |
| [Assurance guide](docs/assurance.md) | Task splitting, independent checks, review, and security limits |
| [Upstream and licenses](THIRD_PARTY.md) | Provenance of bundled components |

## Contribute

Found a confusing step or have a useful workflow? [Contributions are welcome](CONTRIBUTING.md). Bug and feature templates help you share a focused report. CI checks the documentation and tests the studio on Linux and macOS; pull requests need the required Verifier check and code-owner review.

First-party work is [MIT licensed](LICENSE). Vendored components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).
