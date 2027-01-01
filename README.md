<div align="center">

<img src="docs/assets/workbench-cover.png" alt="Luminous shapes connected around a central workbench, representing a team of agents" width="100%">

# Agent Workbench

**A practical place to build your team of AI agents.**

Turn an outcome into a coordinated workflow with reusable roles, skills, and an optional multi-agent runtime.

[Visual website](https://premsinghsodha7.github.io/agent-workbench/) · [Get started](docs/GETTING-STARTED.md) · [How it works](#from-an-idea-to-a-team) · [Build a team](#build-your-team) · [Full guide](docs/STUDIO-GUIDE.md) · [Contribute](CONTRIBUTING.md) · [Security](SECURITY.md)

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

## Explore the visual guide

Visit the [Agent Workbench website](https://premsinghsodha7.github.io/agent-workbench/) for an interactive workflow, step-by-step setup, a worked example, and guidance on reviewing results.

## Choose your starting point

| If you want to… | Start here | You will need |
| --- | --- | --- |
| Try a workflow with your existing assistant | [Use a role and skill](#already-using-codex-claude-code-gemini-antigravity-or-a-chat-assistant) | An agent with access to these files, or a chat where you can paste them |
| Make selected skills available in a project | [Preview skill installation](#bring-skills-into-your-project) | Python 3 and an existing project directory |
| Preview the coordinated Python team | [Run a local dry run](#want-to-see-the-python-team) | Python 3; no API key or model call for the dry run |
| Run the Python team with a model | [Set up the runtime](docs/GETTING-STARTED.md#path-b-run-the-python-studio) | Dependencies, network, an OpenAI API key, and model access |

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

### Bring skills into your project

From the Workbench checkout, preview a small selection for your host and project:

```sh
python3 scripts/install_agent_skills.py --list
python3 scripts/install_agent_skills.py --host codex --target /path/to/project \
  --skill discovery --skill verification
```

The second command only previews the destinations. Review them, then repeat it with `--apply` to copy the selected first-party skills. You can choose `claude`, `gemini`, or `antigravity` instead of `codex`; discovery and invocation depend on the host. Codex discovery has been tested live in this project; the other hosts have not yet been verified here. [See installation details and limitations →](docs/AGENT-SETUP.md)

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

## Improve with evidence

After a task, review what happened, what was verified, and what should change. The optional [local learning review](docs/LEARNING.md) records only explicitly supplied outcome labels and offers rule-based suggestions for a human to investigate. It does not automatically learn from conversations, train a model, or change your skills. Try the synthetic example without writing a history file:

```sh
python3 scripts/learning_review.py analyze --file examples/learning-history.example.jsonl
```

## Find your way around

| Explore | Purpose |
| --- | --- |
| [Getting started](docs/GETTING-STARTED.md) | A step-by-step path from preview to a real run |
| [Visual field guide](docs/STUDIO-GUIDE.md) | Architecture, team design, platform guidance, and examples |
| [Roles](roles/README.md) · [Skills](skills/README.md) | Reusable responsibilities and workflows |
| [Templates](templates/) · [Examples](examples/) | Task briefs, plans, handoffs, and recipes |
| [Requirement-to-result team](examples/requirement-to-result.md) | A configurable example from task brief to reviewed output |
| [Runtime guide](docs/runtime.md) | Setup, configuration, tools, and limitations |
| [Agent setup](docs/AGENT-SETUP.md) | Install selected skills for supported agent hosts |
| [Learning from work](docs/LEARNING.md) | Opt-in local retrospectives and suggestions |
| [Community skill catalogs](docs/skill-ecosystem.md) | Search and use selected upstream skills |
| [Skill examples](docs/skill-examples.md) | Ready-to-adapt prompts for technical and nontechnical work |
| [Framework patterns](docs/framework-patterns.md) | Compare open-source approaches and Workbench limits |
| [Plugins and integrations](docs/PLUGINS.md) | Evaluate host compatibility, permissions, and provenance |
| [Versioning and releases](docs/RELEASING.md) · [Changelog](CHANGELOG.md) | Release checks, tags, and draft release process |
| [Assurance guide](docs/assurance.md) | Task splitting, independent checks, review, and security limits |
| [Upstream and licenses](THIRD_PARTY.md) | Provenance of bundled components |

## Contribute and report security issues

Found a confusing step or have a useful workflow? Start with the [contribution guide](CONTRIBUTING.md), then use the issue and pull request templates to share the problem, evidence, and proposed change. CI runs offline checks on Linux and macOS; the required Verifier and code-owner review support human review.

**Found a vulnerability?** Please use [GitHub's private vulnerability reporting](https://github.com/premsinghsodha7/agent-workbench/security/advisories), following [SECURITY.md](SECURITY.md). Do not post unpatched details or credentials in a public issue.

First-party work is [MIT licensed](LICENSE). Vendored components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).

## Maintainer

Created by **Prem Singh** · [Website](https://premsinghsodha7.github.io/portfolio.html) · [LinkedIn](https://www.linkedin.com/in/premsinghsodha7/) · [GitHub](https://github.com/premsinghsodha7)
