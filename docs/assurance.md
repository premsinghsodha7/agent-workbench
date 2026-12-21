# Assurance from task to handoff

This guide maps the workbench's planning, review, verification, and security capabilities. A role is a set of instructions; it does not prove that a task was completed or that a result is safe.

```mermaid
flowchart LR
    A[Goal and acceptance criteria] --> B[Split scope and dependencies]
    B --> C[Specialists work]
    C --> D[Review evidence and risks]
    D --> F[Coordinator summarizes]
    F --> E[Optional independent test gate]
    E --> G[Human reviews and decides]
```

## What is available today

| Need | Available building block | Practical limit |
| --- | --- | --- |
| Clarify and split work | [Task splitter](../roles/task-splitter.md) and [task decomposition](../skills/task-decomposition/SKILL.md) | Produces a proposed task map; it does not automatically launch or route subtasks. |
| Coordinate | [Coordinator](../roles/coordinator.md), [project manager](../roles/project-manager.md), and the Python runtime | The runtime runs a fixed configured team and synthesizes reports; it is not a persistent job scheduler. |
| Implement | [Software engineer](../roles/software-engineer.md) and opt-in [project tools](runtime.md#opt-in-editing-and-test-execution) | One writer can perform exact replacements in existing allowlisted files. Test code has broader OS access. |
| Review a solution | [Solution reviewer](../roles/solution-reviewer.md), [solution assessment](../skills/solution-assessment/SKILL.md), and [review](../skills/review/SKILL.md) | Findings require accessible evidence and human judgment; model output is not proof. |
| Suggest improvements | [Improvement advisor](../roles/improvement-advisor.md) and [improvement planning](../skills/improvement-planning/SKILL.md) | Suggestions are not implemented automatically. |
| Defend boundaries | [Security reviewer](../roles/security-reviewer.md), [defensive security](../skills/defensive-security/SKILL.md), and explicit project tool permissions | These are scoped safeguards, not a security certification or OS sandbox. |
| Track a run | Per-agent start, completion, failure, and periodic heartbeat messages on stderr | Ephemeral console output only; no persistent dashboard, cancellation service, or distributed queue. |
| Enforce an independent check | Optional `--require-unittest-pass` completion gate | Runs one fixed Python unittest command; it is not a general solution validator or proof of correctness. |
| Document and hand off | [Handoff](../skills/handoff/SKILL.md) and [handoff template](../templates/handoff.md) | A person must review evidence and approve consequential external actions. |

## Review a plan or solution

```sh
python3 studio.py --dry-run --config configs/assurance-review.json \
  "Review a project plan and identify risks"
```

The example config selects a task splitter, solution reviewer, improvement advisor, and security reviewer. In an actual run they each receive the same task concurrently and report to the coordinator. They do **not** see each other's reports or act as a sequential plan–implement–review chain. Supply the artifact in the task or enable appropriate project reads. A dry run calls no model; a live run needs the setup and has the costs and data-sharing constraints described in the [runtime guide](runtime.md).

## Independently gate Python tests

When using the implementation team in a trusted, isolated project, add `--require-unittest-pass` alongside `--allow-unittest` to rerun unittest discovery after the agents finish successfully:

```sh
python studio.py --config configs/implementation.json --project /path/to/project \
  --allow-file src/example.py --edit-file src/example.py \
  --allow-unittest --require-unittest-pass \
  "Implement the requested change and explain the verification."
```

The independent gate runs `python -m unittest discover -s tests` in the selected project. It requires an exit code of zero and a standard unittest summary reporting at least one test. Failure, zero tests, a timeout, or excess output makes the CLI exit nonzero even if an agent says the task passed. The gate does not run when the specialist or coordinator stage already failed. A passing test suite does not prove the task is correct, complete, or secure, and deliberately malicious test code could manipulate its own output or behavior.

The test command is **not sandboxed** and can modify files or access the network outside the edit allowlist with your OS user's permissions. Output is capped at 256 KiB, and the runtime attempts to terminate the process group on a timeout or output-limit failure. Descendants can escape that group; no process cleanup is a substitute for OS isolation. Run only trusted project code in an appropriately restricted environment. Test output may contain sensitive information; inspect it before sharing.

## Research and future work

- [OpenAI Agents SDK agent patterns](https://github.com/openai/openai-agents-python/tree/main/examples/agent_patterns) demonstrates guardrails and human approval flows. These examples are references, not installed features here.
- [Microsoft Agent Framework orchestration samples](https://github.com/microsoft/agent-framework/tree/main/python/samples/03-workflows/orchestrations) show sequential, concurrent, and human-approval patterns. This workbench does not import that framework.
- [OpenAI Evals](https://github.com/openai/evals) is a separate framework for evaluating LLM systems. It is not installed or run by the workbench.

Potential follow-ups include structured evaluation datasets, durable state, richer task routing, bounded retries, and independently isolated command execution. These are future ideas, not current guarantees.
