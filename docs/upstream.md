# Upstream ecosystem and reuse

These established repositories are starting points for capabilities beyond this workbench. Links are references, not installed dependencies. Inspect the specific version, license, dependencies, security posture, and data handling before installing or copying. Individual subdirectories may have different terms. Pin a release or commit in a downstream project and retain required notices. Do not copy secrets or blindly execute installation scripts.

| Project | What it offers | Adoption approach |
| --- | --- | --- |
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Skill format and tooling | Consult the specification and use its tooling to validate skill compatibility. |
| [Anthropic skills](https://github.com/anthropics/skills) | Example skills for a variety of tasks | Review each skill's license and dependencies separately before reuse; some content has different terms. |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Python agent execution, tools and handoffs | Use if building a real application requiring programmatic orchestration; follow its current setup and provider requirements. |
| [Google ADK](https://github.com/google/adk-python) | Agent development and orchestration toolkit | Evaluate when building and testing a programmatic agent system. |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Agent application framework | Evaluate its current docs and maturity against deployment requirements. |
| [Microsoft AutoGen](https://github.com/microsoft/autogen) | Research and multi-agent patterns | Review project status and migration guidance before starting a new integration. |

This workbench's role and workflow files are original, lightweight guidance. Three Anthropic skills are vendored; the optional SDK runtime is configured separately. See [third-party provenance](../THIRD_PARTY.md) and the [runtime guide](runtime.md). A role profile does not create an agent, and a team recipe does not start parallel processes. Choose an actual runtime separately if you need automated orchestration.
