# Learn from completed work

The workbench can help review outcomes and suggest a better next step. It does not silently learn from conversations, train a model, change project instructions, or rewrite skills.

```mermaid
flowchart LR
    A[Work and evidence] --> B[Optional local outcome labels]
    B --> C[Local summary and suggestions]
    C --> D[Human reviews evidence]
    D --> E[Approve and test a change]
```

## Try the example without writing anything

```sh
python3 scripts/learning_review.py analyze --file examples/learning-history.example.jsonl
```

The example contains synthetic labels. The report counts them and generates simple rule-based prompts, such as reviewing task briefs when `missing-context` appears. These are hypotheses to investigate, not evidence that the workflow improved.

## Record your own labels

Recording is **opt-in**. The learning-history utility currently supports macOS and Linux. Choose a private local file in an existing directory and provide labels explicitly:

```sh
python3 scripts/learning_review.py record --file /path/to/private/history.jsonl \
  --outcome blocked --verification not-run --issue missing-context
python3 scripts/learning_review.py analyze --file /path/to/private/history.jsonl
```

Each record contains a timestamp and three fixed labels: `outcome`, `verification`, and `issue`. It contains no prompt, task text, report, source code, API key, or model response. The timestamp and labels still reveal activity; choose storage and retention accordingly. New files are created with owner-only permissions; recording refuses existing files accessible to group or others, final-component symlinks, and hard-linked files. Existing directory permissions and parent-path symlinks are your responsibility. The file is limited to 1 MiB and is intended for a single writer. It is not encrypted or automatically deleted.

## Record labels from the Python studio

To opt in for a live run, supply `--learning-history /path/to/private/history.jsonl` with a regular studio command. For example, after completing the [runtime setup](runtime.md):

```sh
python studio.py --team research --learning-history /path/to/private/history.jsonl \
  "Plan a research brief for an offline-first product."
```

A dry run does not write. After the agent stages, the studio records `complete` or `failed` for **runtime execution**, and `passed`, `failed`, or `not-run` for the independent unittest gate. `complete` does not mean the user's task was actually achieved. If recording fails, the CLI reports failure. Configuration failures and failures before the run returns do not create a history record.

The history is stored locally; the labeling and analysis code does not make network calls. The underlying live studio run still sends its task and selected context to its configured model provider. Avoid storing the history in a public repository or sharing it unintentionally.

## Turn a suggestion into an improvement

Use the [retrospective skill](../skills/retrospective/SKILL.md) and [retrospective template](../templates/retrospective.md) with evidence you are authorized to share. A person or agent should examine representative results, identify actual causes, propose a focused change, and define how to test it. Make or publish changes only within the user's authorization.
