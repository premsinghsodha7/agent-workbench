# Open-source framework patterns

These repositories were inspected as design references. They are separate projects; listing them does not install them, add provider support to the Workbench Python studio, or establish that their tools or plugins are safe. No code or documentation from these sources was copied for the roles and skills introduced here. Verify current status, licensing, dependencies, and host compatibility before adopting one.

| Source | Pattern to examine | Workbench distinction |
| --- | --- | --- |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python/tree/9eb4e8379f905d91c9e71cdba70f9412d36304f2) | Agent tools and handoffs | The optional studio uses this SDK, but its own fixed coordinator and project-tool rules are narrower. |
| [Google ADK](https://github.com/google/adk-python/tree/e4b2ad8a4d7298772a4ae1c9f118094233802a86) | Code-first agent composition and evaluation | ADK is a separate toolkit; the Workbench studio does not automatically run ADK agents. |
| [CrewAI](https://github.com/crewAIInc/crewAI/tree/d317b76f78e86e071d00c4f4f8b76932b851ada4) | Role-based teams and explicit task processes | Workbench role files describe responsibilities; the Python studio does not implement CrewAI's manager process. |
| [Microsoft AutoGen](https://github.com/microsoft/autogen/tree/8390985108cb1e3881f5f7297765758d8ad2540c) | Multi-agent conversations and studio concepts | Historical reference only: the upstream repository states that it is archived and no longer maintained. |

At the inspected revisions, Google ADK is Apache-2.0; CrewAI and the OpenAI Agents SDK are MIT. AutoGen states that its code is MIT and its documentation and other content are CC BY 4.0. These notes are not a substitute for reviewing the license of the exact material and dependencies you use.

## Applying a pattern here

1. Start with the task, authorized context, and acceptance criteria. Choose the smallest useful team.
2. Preview an existing configuration, such as `python3 studio.py --dry-run --config configs/assurance-team.json "Assess a proposed change"`.
3. Review the selected roles and skills. For another host, provide the files through that host's documented mechanism; delegation and tools are host-specific.
4. Inspect actual outputs and tool notices, run relevant checks independently, and record limitations. A pattern or instruction file does not itself grant tools or prove a task succeeded.

See [team coordination](teamwork.md), [runtime limitations](runtime.md), and [third-party notices](../THIRD_PARTY.md).
