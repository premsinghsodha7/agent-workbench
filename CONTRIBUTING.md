# Contributing

Thank you for helping improve Agent Workbench. Start with the [field guide](docs/STUDIO-GUIDE.md) and [working agreement](docs/working-agreement.md).

For a bug report, include the relevant version or commit, operating system, the smallest reproduction, expected and actual behavior, and sanitized logs. Never include API keys, private project files, or personal information.

For a change:

1. Describe the user problem and check existing discussions or issues when available.
2. Keep the scope focused. Preserve third-party files and notices; document the exact source, version, and applicable license for any new upstream content.
3. Update examples and documentation when behavior changes. Distinguish implemented features from plans and describe real permission boundaries.
4. Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests`. Install `requirements.txt` in an isolated environment for SDK-dependent tests; report skips and any live tests separately.
5. Include a concise description, verification evidence, and known limitations in the pull request. Do not include secrets or private data in examples, logs, or test fixtures.

Project test execution is not sandboxed; run untrusted tests only in an appropriately isolated environment. Please avoid filing exploitable vulnerability details in a public issue. A dedicated private security reporting channel has not yet been established.

First-party project files are licensed under the [MIT License](LICENSE). By submitting a contribution for inclusion, you agree to license your contribution under those terms and confirm that you have the right to submit it. Vendored third-party components retain their own licenses; see [THIRD_PARTY.md](THIRD_PARTY.md).
