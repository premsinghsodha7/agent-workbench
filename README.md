# Agent Workbench

**Build a team of agents around the work you actually need done.** Agent Workbench combines reusable roles, skills, examples, and an optional Python runtime for software delivery, research, writing, and operations.

[Read the visual field guide](docs/STUDIO-GUIDE.md) · [Explore roles](roles/README.md) · [Browse skills](skills/README.md) · [Run the studio](docs/runtime.md) · [See examples](examples/)

```mermaid
flowchart LR
    A[Your goal] --> B[Choose roles and skills]
    B --> C[Set tools and permissions]
    C --> D[Agents work and report]
    D --> E[Review evidence and results]
    E --> F[Accept or improve]
```

## Pick your starting point

| I want to… | Start here |
| --- | --- |
| Understand the system and create a team | [Visual field guide](docs/STUDIO-GUIDE.md) |
| Use Codex, Claude Code, Gemini, Antigravity, or chat | [Agent compatibility guide](docs/STUDIO-GUIDE.md#5-use-the-workbench-with-your-agent) |
| Run a model-backed team from Python | [Runtime guide](docs/runtime.md) |
| Use an existing task recipe | [Software](examples/android-feature.md) · [Research](examples/research-report.md) · [Operations](examples/operations-process.md) · [Learning](examples/learning-plan.md) |
| Customize responsibilities and workflows | [Roles](roles/README.md) · [Skills](skills/README.md) · [Templates](templates/) |

## Try it in a minute

```sh
git clone https://github.com/premsinghsodha7/agent-workbench.git
cd agent-workbench
python3 studio.py --dry-run --team software "Plan an offline notes search"
```

The dry run uses local files only. It displays the team; it does not run agents or require an API key. To run a model-backed team, follow the [runtime setup](docs/runtime.md). The Python runtime currently uses the OpenAI Agents SDK and requires an OpenAI API key, network, and model access. Usage may incur charges.

## How it fits together

- **Roles** define responsibilities; **skills** describe methods; **tools** provide actions the host actually allows.
- Use the files as context with an existing agent, or run the optional studio to coordinate model-backed specialists and a coordinator.
- Choose a built-in team or customize one with JSON. Optional project reads, text edits, and Python unittest execution require explicit flags.
- Inspect the results, sources, diffs, and actual test output. Agents can be wrong; roles and instructions alone do not enforce permissions.

> **Project tests are not sandboxed.** If enabled, test code runs with your operating-system user's permissions and can access files or the network outside the edit allowlist. Use trusted code and suitable isolation. Read the [runtime guide](docs/runtime.md) before enabling project tools.

## Repository map

| Path | What's inside |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Core working instructions |
| [docs/](docs/) | Visual guide, runtime, architecture, and teamwork |
| [roles/](roles/README.md) | Reusable specialist profiles |
| [skills/](skills/README.md) | Focused workflows and methods |
| [configs/](configs/) | Example studio teams |
| [examples/](examples/) | Technical and nontechnical task recipes |
| [templates/](templates/) | Briefs, plans, decisions, and handoffs |
| [vendor/](vendor/) | Selected upstream skills and their licenses |
| [THIRD_PARTY.md](THIRD_PARTY.md) | Upstream provenance and license information |

The portable instructions can be used with different agents by explicitly providing the files. Native discovery, model availability, tool access, and delegation vary by product; no provider integration is implied by a role file. Vendored skills are not automatically installed or loaded by the Python runtime.

Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests` for offline checks. Tests requiring the optional SDK may be skipped if it is not installed.

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md) for validation and reporting guidance. Vendored components retain their own licenses, listed in [THIRD_PARTY.md](THIRD_PARTY.md). A project-wide license for first-party files has not yet been selected.
