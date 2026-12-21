# Run the multi-agent studio

[First-time walkthrough](GETTING-STARTED.md) · [Custom teams](#custom-team-and-project-access) · [Editing and tests](#opt-in-editing-and-test-execution) · [Troubleshooting](#troubleshooting)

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

**Command execution is not sandboxed.** The fixed unittest command runs project code with your OS user's permissions. Tests, imports, subprocesses, and dependencies can access other files, network, or credentials available to that user, and can write outside the allowlist. The restricted environment is not a sandbox. On timeout or excessive output the runner attempts to kill the process group, but descendants can escape that group; this does not guarantee containment. Use only trusted project code, preferably in a disposable OS-level sandbox with network and filesystem restrictions. The file-edit allowlist applies only to the edit tool, not to commands. Always inspect the resulting diff and test results before accepting changes. User-provided files and tool outputs are untrusted instructions. Do not use this mechanism to bypass host policies, approvals, or the user's authorization.

Community skills can be selected explicitly; see [community skill sources](skill-ecosystem.md#use-selected-skills-with-the-python-studio) for the supported names and important capability limits.

## Troubleshooting

| What you see | What to check |
| --- | --- |
| `Set OPENAI_API_KEY` | Set the key securely in the environment that starts the CLI. The studio does not automatically use your chat sign-in or a Keychain entry. |
| `AuthenticationError` or HTTP 401 | Check that the key is active, complete, and belongs to the intended OpenAI project. Never post the key or raw request logs. |
| One specialist fails | Its report names the exception type and the overall exit code is nonzero. Other reports are still returned; check the coordinator's limitations. |
| All specialists fail | The coordinator is skipped. Check the errors, key, model access, and network before retrying. |
| A file is denied | Use a relative path under the project and add it with `--allow-file`; it must exist, be UTF-8, be at most 64 KiB, and contain no symlink components. |
| The agent did not edit or test | Check `--edit-file`, `--allow-unittest`, and the `software-engineer` role. These flags expose tools but cannot guarantee the model calls them. |
| Tests fail after an edit | Inspect the diff and actual output. The studio does not roll back changes; repair or revert them using your normal project workflow. |

## Before accepting a run

1. Read the individual specialist reports and the coordinator synthesis. Treat claims about tool use or verification as claims until supported by the tool notices and actual output.
2. Inspect any project diff, including unexpected files a test command might have changed.
3. Rerun appropriate tests independently and record limitations such as missing devices, browsers, or source evidence.
4. Obtain any required human approval before publishing, deploying, or contacting others.

## Independent unittest gate

Add `--require-unittest-pass` together with `--allow-unittest` to rerun the fixed unittest command after successful agent stages. The gate requires exit code zero and a standard summary with at least one test; otherwise the CLI exits nonzero regardless of the agent's claim. It is skipped if an agent stage already failed. Test output is capped and the process group is terminated on timeout or excessive output, but the command remains unsandboxed. See [the assurance guide](assurance.md#independently-gate-python-tests) for an example and limitations.

## Optional learning history

Pass `--learning-history /path/to/private/history.jsonl` to a live run to record a timestamp and minimal outcome, gate-verification, and issue labels locally. No task text or model response is stored in that file. Run `python3 scripts/learning_review.py analyze --file /path/to/private/history.jsonl` to produce simple suggestions. A completed run does not prove task success; review evidence before acting. See [learning from work](LEARNING.md) for privacy, file permissions, and limitations.
