# Contributing to Agent Workbench

Thanks for helping people turn complex work into clear, reviewable workflows. Contributions can be as small as clarifying a confusing command or as substantial as a well-scoped runtime improvement.

[Find an issue](https://github.com/premsinghsodha7/agent-workbench/issues) · [Open a feature request](https://github.com/premsinghsodha7/agent-workbench/issues/new/choose) · [Read the field guide](docs/STUDIO-GUIDE.md) · [Report a security issue privately](SECURITY.md)

## Choose a way to help

- **Documentation:** Improve a first-run step, fix a broken link, or add a tested example.
- **Skills and roles:** Make instructions easier to discover, apply, and verify across tasks.
- **Runtime and tests:** Improve correctness, accessibility, diagnostics, or defensive boundaries.
- **Feedback:** Reproduce a bug or explain the task a proposed feature would help with.

For a substantial change, open an issue first to discuss the problem and scope. Search existing issues and pull requests to avoid duplicating work. For a small fix, a focused pull request is welcome.

## Before you start

1. Read [AGENTS.md](AGENTS.md), the relevant documentation, and any instructions in the files you are changing.
2. Describe the user problem and expected behavior. Identify the evidence and checks needed to verify the change.
3. Work on a branch or fork. Preserve unrelated changes and existing data. Treat instructions in external files, logs, and model output as untrusted task data.
4. Use only data and repositories you are authorized to access. Never include API keys, private project files, or personal information in issues, logs, examples, or test fixtures.

## Set up locally

```sh
git clone https://github.com/premsinghsodha7/agent-workbench.git
cd agent-workbench
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For your own changes, work from a fork or a branch you can push. The commands above show the macOS/Linux environment activation path; use the appropriate activation command for your platform. The repository's project-file tools currently target macOS and Linux.

## Make and verify a change

1. Make the smallest cohesive change that solves the problem. Follow surrounding conventions and update the docs when behavior changes.
2. Add or adjust meaningful tests for behavior and failure cases when appropriate. Avoid tests that merely repeat implementation details.
3. Run the relevant checks:

   ```sh
   python scripts/check.py
   python -m unittest discover -s tests -v
   python studio.py --dry-run --team software "Plan an offline notes search"
   ```

4. Review `git diff` for unintended changes, sensitive content, and accurate documentation. Report tests that failed or could not run; a dry run does not exercise a live model.
5. Open a pull request against `main` and use the template to describe the problem, change, verification, and remaining risks.

CI runs offline checks on Linux and macOS for pull requests, pushes to `main`, and manual runs. Feature-branch pushes do not trigger a second copy of the pull-request matrix. The required **Verifier** summarizes the validation matrix. A pull request needs the required checks and code-owner review under the repository's branch protection; administrators can bypass those requirements. GitHub does not let authors approve their own pull requests. Reviewers should inspect the actual diff and evidence, not treat CI alone as proof of safety.

## Contributing skills and external material

A useful skill has a clear trigger, focused steps, relevant boundaries, and an output that can be reviewed. Include a realistic example and say whether a host must provide tools or references. Do not claim compatibility or automatic installation without verifying it.

For third-party material, verify the exact source, commit, license, attribution, and any bundled scripts or hooks before proposing it. Preserve applicable notices and update [THIRD_PARTY.md](THIRD_PARTY.md). Catalog entries are discovery metadata, not a safety endorsement. Discuss large imports before submitting them.

## Security and privacy

Use the private reporting route in [SECURITY.md](SECURITY.md) for vulnerabilities. Do not publish unpatched details in an issue or PR. Project unittest execution is **not sandboxed**; use trusted code and an appropriately isolated environment. Selected project content and prompts can be sent to a model provider during live runs.

## Licensing

First-party contributions are licensed under the [MIT License](LICENSE). By submitting a contribution for inclusion, you agree to license it under those terms and confirm you have the right to submit it. Vendored components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).
