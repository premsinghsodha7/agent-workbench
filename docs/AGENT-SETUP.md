# Set up a project for your agent

Use the same first-party Workbench skills with several agent hosts. The installer copies selected skill files into an existing project; it does not install the agent itself, set credentials, change project instructions, or enable third-party plugins.

| Host | Project skill path | Documentation |
| --- | --- | --- |
| Codex | `.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/` | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Gemini CLI | `.gemini/skills/` | [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Google Antigravity | `.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills/) |

These paths come from the hosts' documentation. Discovery, permissions, and skill invocation can vary by version and surface. A live discovery test has been performed for Codex; Claude Code, Gemini CLI, and Antigravity discovery have not yet been verified in this project.

## Preview, then install

Run these commands from the Agent Workbench checkout and replace the project path with an existing directory:

```sh
python3 scripts/install_agent_skills.py --list
python3 scripts/install_agent_skills.py --host claude --target /path/to/project \
  --skill discovery --skill verification
```

The second command is a preview and makes no changes. After reviewing the destinations, add `--apply` to install. Use `--host codex`, `--host gemini`, or `--host antigravity` for the other paths. To select every **first-party** skill, use `--all` instead of `--skill`; review the selection before applying it.

The installer copies each `SKILL.md` and the first-party MIT license. It refuses existing skill destinations and symlinked host/skills directories; it does not overwrite existing `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or other project instructions. If an error occurs during writes, inspect any partial output before retrying. This utility is not a sandbox against a malicious process modifying the destination concurrently. It does not install or audit community skills. Codex and Antigravity intentionally share `.agents/skills/`, so installing the same skill for both into one project is unnecessary and is rejected as a collision.

For Codex-specific examples and a project-instructions template, see [the Codex workspace guide](CODEX-WORKSPACE.md). The original `install_codex_skills.py` command remains available and defaults to Codex for compatibility.

## Chat assistants and other models

For a chat product, attach or paste the relevant role and skill files along with your task. If a host supports DeepSeek or another model, supply those files through the host's documented mechanism. A model by itself does not guarantee file access, delegation, automatic skill discovery, or tools. The Workbench Python studio remains configured for the OpenAI Agents SDK; this installer does not add other model providers to that runtime.

## Community skills

[Search the pinned community catalogs](skill-ecosystem.md). Only selected skills are vendored and their licenses and instructions need review. `--all` means first-party Workbench skills, not every upstream catalog entry. No upstream scripts, hooks, or plugins are automatically enabled.
