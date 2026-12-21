# Build your Codex workspace

Use Agent Workbench as a set of reusable project skills and role guides inside a project you already own. For Claude Code, Gemini CLI, and Antigravity, see [agent setup](AGENT-SETUP.md). The setup is local, preview-first, and does not need an OpenAI API key. Codex itself needs its own supported sign-in and permissions.

```mermaid
flowchart LR
    A[Your project] --> B[Preview selected skills]
    B --> C[Install into project scope]
    C --> D[Start or refresh Codex]
    D --> E[Describe the task and invoke skills]
    E --> F[Inspect evidence and review changes]
```

## 1. Choose skills

From the Agent Workbench repository, list the first-party skills:

```sh
python3 scripts/install_codex_skills.py --list
```

Start with a few that match the work. For a software project, `discovery`, `implementation`, and `verification` cover a useful first cycle. For research or planning, try `source-research`, `writing-editing`, and `project-coordination`. The full [skills catalog](../skills/README.md) explains each one.

## 2. Preview and install

Replace `/path/to/your-project` with an **existing** project directory. Preview is the default and makes no changes:

```sh
python3 scripts/install_codex_skills.py --target /path/to/your-project \
  --skill discovery --skill implementation --skill verification
```

Review the paths, then repeat the command with `--apply`:

```sh
python3 scripts/install_codex_skills.py --target /path/to/your-project \
  --skill discovery --skill implementation --skill verification --apply
```

Each selected first-party `SKILL.md` and its MIT license is copied to `.agents/skills/<name>/` in the target project. The installer does not modify an existing `AGENTS.md`, install packages, change global settings, or fetch anything from the network. It rejects existing destination folders and symlinked `.agents` or `.agents/skills` directories; it does not overwrite an existing skill. If a filesystem error occurs during installation, inspect any partial output before retrying. This is a convenience utility, not a sandbox against another process changing the destination concurrently.

To preview **all first-party Workbench skills**, use `--all` instead of the repeated `--skill` flags; add `--apply` only after reviewing the selection:

```sh
python3 scripts/install_codex_skills.py --target /path/to/your-project --all
python3 scripts/install_codex_skills.py --target /path/to/your-project --all --apply
```

The installer copies skills only. Role profiles remain in the workbench repository; provide them explicitly as context if your agent needs them. This does **not** install the third-party catalogs or their scripts. Start with a small selection to reduce duplicate names and context overhead. Codex may discover skills with the same name from other locations; check your host's skill list if that happens.

## 3. Add project context

If your project already has `AGENTS.md`, review and preserve it. Otherwise, use the [starter template](../templates/codex-workspace/AGENTS.md) as a starting point and replace its placeholders with your actual project context and checks. The installer does not create this file for you.

Tell Codex the outcome, constraints, and acceptance criteria. For example:

```text
Use the discovery and verification skills to inspect this project's notes
search flow. Identify the relevant code and current behavior, then propose the
smallest change needed for offline search. Preserve existing data, run relevant
checks where available, and report actual results and any gaps.
```

Codex can also be asked to use a skill explicitly by name; supported clients provide a skill picker. Follow the [official Codex skill guidance](https://learn.chatgpt.com/docs/build-skills) for discovery and invocation in your version. If a newly installed skill does not appear, restart the session and inspect the available skills. Installation only places files; automatic invocation is not guaranteed.

## 4. Coordinate a larger task

For independent work, you can ask a host that supports and permits delegation to split tasks among agents. Define the owner and scope for each task, avoid overlapping writes, and have the coordinator inspect and integrate the results. For example:

```text
If subagents are available and permitted, delegate read-only investigation:
- One agent maps the current data flow.
- One reviews test coverage and accessibility gaps.
Wait for both, reconcile their evidence, and propose a focused implementation.
Do not publish, deploy, or send messages without approval.
```

The user's instructions, project rules, and host permissions govern delegation and tools. More agents can use more tokens and do not guarantee better results. [Official subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents) describes availability and controls.

## 5. Explore additional community skills

[Search the pinned community catalogs](skill-ecosystem.md#search-the-full-upstream-indexes-offline) or read the [bundled selection](skill-ecosystem.md). These are not included in `--all`: their provenance, licenses, scripts, hooks, and permissions must be assessed individually. The Python studio uses a separate configuration and API-based runtime; the Codex installer does not configure it.

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Installer reports a destination exists | Inspect the existing skill and choose a different name or remove it manually only if you intend to replace it. The installer never overwrites it. |
| A skill does not appear in Codex | Confirm the project opened is the target directory and the file is at `.agents/skills/<name>/SKILL.md`; restart or refresh Codex and check your version's documentation. |
| Duplicate skill names appear | Check project and user/global skill locations; the host may show both. Remove or rename only after checking which copy you need. |
| The agent cannot follow an instruction | Confirm the relevant tool or file access is actually available and permitted. A skill file does not grant capabilities. |
| An installation stops halfway | Inspect the listed destination and any partial folders; the installer deliberately avoids deleting or overwriting files. |
