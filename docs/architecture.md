# Architecture

The workbench has four layers:

1. **Authority:** host policies and permissions, user instructions, and project instructions determine what is allowed. This repository cannot override them.
2. **Operating agreement:** `AGENTS.md` establishes compact defaults. More specific applicable project instructions may refine them.
3. **Skills:** focused procedures loaded on demand. Each describes when to use it, inputs, actions, and outputs. Skills are guidance, not autonomous agents or executables.
4. **Artifacts:** optional task briefs, plans, decisions, and handoffs record only what helps the work continue or be reviewed.

The workflow is iterative: discover → plan → implement → verify → review → hand off. Return to an earlier step when evidence changes. Small tasks can combine or skip steps. Review and verification are distinct: review looks for defects and risks; verification exercises relevant behavior.

For parallel work, an orchestrator retains responsibility, assigns non-overlapping scopes, records dependencies, and integrates the results. Parallelism is optional and depends on the host and user. See [working agreement](working-agreement.md).
