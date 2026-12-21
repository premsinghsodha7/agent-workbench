# Real-project example: fix encoded Markdown links

This case study records a live run on an isolated checkout of Agent Workbench itself, starting at commit `1b13953`. It is an example of a real project and bounded agent workflow, not a benchmark or a guarantee about other runs.

## Task and setup

The documentation checker reported a broken link for a real local filename when a Markdown link used `%20` for a space. Before the run, a regression test created `design notes.md` and linked to `design%20notes.md`; the check failed. A companion test confirmed a genuinely missing file was still rejected.

The operator used the OpenAI Agents SDK studio with the implementation configuration (`software-engineer`, `quality-engineer`, then `coordinator`) and model `gpt-4.1-mini`. The selected project files were `scripts/check.py` and `tests/test_markdown_links.py`; only `scripts/check.py` was editable. The Python unittest tool and independent gate were enabled explicitly. Only authorized project content was supplied; the API key was obtained from the operator's secret manager and was not included in the task or repository.

After configuring the API key securely, the command had this shape from the project checkout:

```sh
python studio.py --config configs/implementation.json --project . \
  --allow-file scripts/check.py --allow-file tests/test_markdown_links.py \
  --edit-file scripts/check.py --allow-unittest --require-unittest-pass \
  "Fix the percent-encoded local Markdown link regression; inspect the allowed files and run the enabled tests."
```

The test file was prepared before the run; it is included with this example's change. The dry run previews configuration but does not call a model. Live calls can incur charges and send task text and selected content to the provider. The unittest command executes project code with the operating-system user's permissions and is **not sandboxed**.

## What happened

1. The engineer read both allowlisted files, edited the checker, and invoked the unittest tool. Tool notices confirmed those actions.
2. The quality agent read the files and suggested using `unquote_plus`; it also said it would run tests, although it had no test tool. The coordinator summarized the work but did not resolve that disagreement.
3. The independent gate ran unittest discovery and reported **50 tests passed** with exit code zero. That is evidence about the run, not proof that the proposed patch was complete.
4. The subsequent Codex review rejected the `unquote_plus` suggestion: a literal `+` in a URL path is not a space. The patch was refined to decode only the filesystem lookup, keeping the prior classification of external and absolute links. Regression cases were added for literal plus signs and encoded leading slashes.
5. The runtime was also changed to tell read-only specialists explicitly that they cannot edit or execute tests, and to describe proposed checks as proposals. A second live read-only review identified the correct plus-sign behavior, but its coordinator still made conflicting statements about whether tests had run. Coordinator instructions were further tightened; these prompt changes do not guarantee model behavior. Query strings, fragments, and encoded plus signs received additional coverage. The final independent local suite passed **56 tests**; the documentation checker and `git diff --check` also passed.

The agent-authored edit was reviewed and refined after the live run. The 50-test gate applies to the original live-run state; the 56-test result applies to the subsequent changes. An operator must still inspect the diff, review the reports, and verify outcomes before accepting or publishing changes.
