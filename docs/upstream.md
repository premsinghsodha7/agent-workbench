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

This workbench's role and workflow files are original, lightweight guidance. Selected third-party skills are vendored; the optional SDK runtime is configured separately. See [community skill sources](skill-ecosystem.md), [third-party provenance](../THIRD_PARTY.md) and the [runtime guide](runtime.md). A role profile does not create an agent, and a team recipe does not start parallel processes. Choose an actual runtime separately if you need automated orchestration.

## Architecture references

- [OpenAI Agents SDK cookbook: sandboxed workflows](https://github.com/openai/openai-cookbook/tree/main/examples/agents_sdk) illustrates separating the trusted coordinator from tool execution and treating workspaces as lower-trust inputs.
- [Microsoft Agent Framework orchestration samples](https://github.com/microsoft/agent-framework/tree/main/python/samples/03-workflows/orchestrations) illustrate concurrent, sequential and handoff patterns. This studio uses a single writer followed by parallel readers when editing is enabled.
- [OpenHands](https://github.com/All-Hands-AI/OpenHands) provides a broader agent development environment and execution infrastructure. Its sandbox and deployment capabilities are not included here.
- [Anthropic skills](https://github.com/anthropics/skills) supplies the vendored skills documented in [third-party provenance](../THIRD_PARTY.md). Individual skill licenses differ; review them separately.

References inform the design; no code from these architecture examples is copied into this runtime. Automated agents remain bounded by their configured permissions and require review for consequential actions.
- [OpenAI plugins](https://github.com/openai/plugins) contains independently licensed plugins and skills. The Apache-licensed Android emulator QA skill is vendored with its own license; see [third-party provenance](../THIRD_PARTY.md). Some other plugin paths lack a clear license and have not been copied.

## Assurance references

- [OpenAI Agents SDK patterns](https://github.com/openai/openai-agents-python/tree/main/examples/agent_patterns): guardrails and human approvals.
- [OpenAI Evals](https://github.com/openai/evals): a separate evaluation framework; not installed here.
- [Microsoft Agent Framework orchestration](https://github.com/microsoft/agent-framework/tree/main/python/samples/03-workflows/orchestrations): examples of coordination and approvals.

These are references; no code from these examples was copied or executed for the assurance features. See [assurance](assurance.md) for what the workbench actually implements.
