# Run the multi-agent studio

This optional Python CLI uses the OpenAI Agents SDK to run three specialist agents concurrently, then a coordinator synthesizes their reports. The profiles and skills are read from this repository and passed as text. The agents have no browsing, shell, filesystem, or publishing tools. They cannot inspect a project or verify facts on their own; provide appropriate context and independently check their output.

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

Avoid saving your key in the repository or shell history; use your platform's secret manager where possible. The default model is `gpt-4.1-mini`; select another model available to your account using `--model`. Teams: `software`, `research`, and `operations`. A run makes at least four model calls, and failures or retries can incur additional calls. No live web search or automatic source verification is provided. Specialist failures are identified in the synthesis input; if all specialists fail, the coordinator is skipped; if the coordinator fails, completed specialist reports are preserved. Either failure produces a nonzero exit status.

The vendor skills in `vendor/anthropic-skills/` are provided for compatible agent hosts to read explicitly, including their bundled files and instructions. Example: “Read vendor/anthropic-skills/internal-comms/SKILL.md and draft an internal status update from these facts; do not send it.” Follow your agent's documentation to register skills. The studio's fixed teams currently use its own role and skill profiles, not the vendored skills; copying files here does not auto-install them in Codex or another host.

Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests` for offline checks. A real SDK run additionally requires credentials, connectivity and model access; dry run does not validate those.
