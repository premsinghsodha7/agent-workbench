# Third-party components

The root [MIT License](LICENSE) applies to first-party project files. The components below retain their own upstream licenses and notices.

## Anthropic example skills

The unmodified directories under `vendor/anthropic-skills/` come from [anthropics/skills](https://github.com/anthropics/skills), commit `c82f95bc9d46711013adb11f692bcd915f559ce0`: `internal-comms`, `frontend-design`, and `webapp-testing`. Each directory includes its upstream Apache 2.0 `LICENSE.txt` and associated supporting files. Preserve these files and notices when redistributing. Review their instructions, dependencies, and host compatibility before use; they were originally written for Claude and are not automatically loaded by the studio runtime.

## OpenAI Agents SDK

The optional Python runtime depends on `openai-agents` version 0.28.0 from [openai/openai-agents-python](https://github.com/openai/openai-agents-python), MIT licensed. The package is installed separately and is not vendored. Upstream source inspected at commit `9eb4e8379f905d91c9e71cdba70f9412d36304f2`; upstream license: https://github.com/openai/openai-agents-python/blob/9eb4e8379f905d91c9e71cdba70f9412d36304f2/LICENSE. Transitive dependencies have their own licenses; inspect the installed distributions before redistribution. Exact direct version pin does not lock transitive dependencies.

The `theme-factory` directory is also copied unmodified from the same Anthropic commit and includes its Apache 2.0 license and assets. The skill was written for Claude and should be reviewed before use with other hosts.

## OpenAI plugins: Android emulator QA

`vendor/openai-plugins/android-emulator-qa` is copied unmodified from [openai/plugins](https://github.com/openai/plugins), commit `9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4`, path `plugins/test-android-apps/skills/android-emulator-qa`. Its Apache 2.0 license and bundled scripts are included. The skill suggests actions that can modify an emulator or clear logs; host and user permissions take precedence. It is not loaded by the Python runtime automatically.
