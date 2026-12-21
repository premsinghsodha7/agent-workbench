# Agent Workbench

A portable operating system for getting useful, reviewable work from coding agents. Use it for a small fix or a larger feature: start with the outcome, inspect the evidence, make a proportionate plan, implement, verify, and hand off what changed.

## Start here

1. Copy the relevant parts of this repository into your project, or keep it as a reference alongside your project. Read your agent's documentation for its actual instruction and skill discovery paths; simply placing files here does not install them.
2. Adapt [AGENTS.md](AGENTS.md) to the project and its existing instructions. Keep existing project rules and resolve conflicts explicitly.
3. Give your agent a concrete task, constraints, and acceptance criteria. Use [task brief](templates/task-brief.md) when useful.
4. Ask it to follow the workflow in [working agreement](docs/working-agreement.md), loading only the [skills](skills/README.md) relevant to the task.
5. Review the result and evidence before approving external or irreversible actions.

**Example prompt**

> Read AGENTS.md and skills/README.md. Add offline search to the notes screen. Preserve existing data and accessibility behavior. Inspect the project first, make a proportionate plan, implement the change, run relevant checks, and report results and limitations. Ask before deployment or contacting anyone.

## Map

| Path | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Compact project-wide agent instructions |
| [docs/working-agreement.md](docs/working-agreement.md) | Lifecycle, authority and decision rules |
| [docs/architecture.md](docs/architecture.md) | How instructions, skills, artifacts and agents fit together |
| [skills/](skills/README.md) | Focused, reusable task playbooks |
| [templates/](templates/) | Optional briefs, plans, decisions and handoffs |
| [examples/](examples/) | A worked example of the workflow |
| [scripts/check.py](scripts/check.py) | Check repository structure and local Markdown links |

## Compatibility

`AGENTS.md` is a common convention, but discovery and precedence vary by tool. Skills use a simple `SKILL.md` with YAML frontmatter; supported fields and installation paths differ between agents. If an agent cannot load skills, reference the files explicitly in its prompt. These files guide behavior; they do not grant permissions or enforce security. User instructions, platform policies, and the target project's rules always take precedence.

Run `python3 scripts/check.py` to validate this repository. No dependencies are required.

## Build a team

Choose profiles from the [role catalog](roles/README.md), match them with [specialist skills](skills/README.md), and follow the [teamwork guide](docs/teamwork.md). Start with the [Android feature](examples/android-feature.md), [research brief](examples/research-report.md), [product launch](examples/product-launch.md), [learning plan](examples/learning-plan.md), or [operations process](examples/operations-process.md) examples.

Explore established frameworks and skills in the [upstream ecosystem guide](docs/upstream.md). This repository is a portable instruction and workflow kit; it does not itself run multiple agents or install those projects.

## Run a team with the SDK

The optional [studio runtime](docs/runtime.md) runs three specialists in parallel and a coordinator using the OpenAI Agents SDK. Start with `python3 studio.py --dry-run --team software "Plan a notes search feature"`, then follow the setup guide for a live API run. By default the runtime has no project access; opt in to file reads and edits for explicit files. A separate opt-in can run project unit tests, which are not sandboxed. See the runtime guide before enabling either.

Three upstream Apache-licensed skills are included under [vendor/anthropic-skills](vendor/anthropic-skills/). See [third-party provenance](THIRD_PARTY.md) for versions and license details.
