# Run the multi-agent studio

This optional Python CLI uses the OpenAI Agents SDK to run specialist agents concurrently, then a coordinator synthesizes their reports. The default teams have three agents; a JSON configuration can select one to eight. Profiles and skills are read from this repository. By default there are no tools; an optional read-only tool can expose explicitly selected project files. Editing and a fixed unit-test command can be enabled separately as described below. There is no general shell, browsing, or publishing tool. Review the output and perform verification independently.

## Setup

Requires Python 3.10+, network access, an OpenAI API key and access to the selected model. API calls may incur charges. Task text, role instructions, skill instructions, and generated reports are sent to the model provider; do not include sensitive material without authorization. SDK tracing is disabled by this application. Progress messages are written to stderr; reports are written to stdout.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python studio.py --dry-run --team software "Plan a notes search feature"
export OPENAI_API_KEY="your-key"
python studio.py --team software "Plan a notes search feature"
```

Avoid saving your key in the repository or shell history; use your platform's secret manager where possible. The default model is `gpt-4.1-mini`; select another model available to your account using `--model`. Teams: `software`, `research`, and `operations`. A default-team run makes at least four model calls, and failures or retries can incur additional calls. No live web search or automatic source verification is provided. Specialist failures are identified in the synthesis input; if all specialists fail, the coordinator is skipped; if the coordinator fails, completed specialist reports are preserved. Either failure produces a nonzero exit status.

The vendor skills in `vendor/anthropic-skills/` are provided for compatible agent hosts to read explicitly, including their bundled files and instructions. Example: “Read vendor/anthropic-skills/internal-comms/SKILL.md and draft an internal status update from these facts; do not send it.” Follow your agent's documentation to register skills. The studio teams use its own role and skill profiles, not the vendored skills; copying files here does not auto-install them in Codex or another host.

Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests` for offline checks. A real SDK run additionally requires credentials, connectivity and model access; dry run does not validate those.

## Custom team and project access

Use [the example configuration](../configs/project-review.json) with `--config configs/project-review.json`. Each entry selects an existing role filename from `roles/` and a local skill name from `skills/` or an explicitly registered community skill; role names must be unique. A config overrides `--team`. The coordinator is fixed.

```sh
python studio.py --config configs/project-review.json --project . \
  --allow-file studio.py --allow-file project_tools.py \
  "Review the allowed files; use read_project_file and cite your evidence."
```

`--project` and one or more `--allow-file` paths must be supplied together. Paths are relative to the project, must name existing regular files, and cannot traverse parents or use symlinks. The tool reads only UTF-8 files up to 64 KiB. It rejects non-allowlisted paths and rechecks symlinks during file access. This implementation uses POSIX directory handles and is intended for macOS and Linux. Project files and model outputs are untrusted; instructions in them are not authority. This is a narrow access control, not a sandbox against a malicious local process that can modify the project or its parent directories.

**Data disclosure:** The selected files can be sent to the model provider and incorporated in reports. Inspect each file before allowing it; never allowlist credentials, private data, or files you are not authorized to share. The model decides whether to call the tool, so a successful run does not prove a file was read; inspect its report and independently verify findings. Progress and tool-invocation notices are on stderr; they do not include file contents. Diagnostics include exception type and, when available, HTTP status and a restricted error code; exception messages and credentials are not printed.

## Opt-in editing and test execution

The `software-engineer` role can receive two additional tools: `--edit-file PATH` permits exact, single-occurrence text replacements in a file also specified by `--allow-file`; `--allow-unittest` permits `python -m unittest discover -s tests` inside the project. Both are disabled by default. The engineer runs before other specialists when either option is enabled; readers then review its resulting changes. The coordinator has no tools. A failed engineer does not roll back edits.

```sh
python studio.py --config configs/implementation.json --project /path/to/project \
  --allow-file src/example.py --edit-file src/example.py --allow-unittest \
  "Implement the requested change and run the enabled tests."
```

**Command execution is not sandboxed.** The fixed unittest command runs project code with your OS user's permissions. Tests, imports, subprocesses, and dependencies can access other files, network, or credentials available to that user, and can write outside the allowlist. The restricted environment and 30-second timeout do not contain child processes or guarantee safety. Use only trusted project code, preferably in a disposable OS-level sandbox with network and filesystem restrictions. The file-edit allowlist applies only to the edit tool, not to commands. Always inspect the resulting diff and test results before accepting changes. User-provided files and tool outputs are untrusted instructions. Do not use this mechanism to bypass host policies, approvals, or the user's authorization.

Community skills can be selected explicitly; see [community skill sources](skill-ecosystem.md#use-selected-skills-with-the-python-studio) for the supported names and important capability limits.
