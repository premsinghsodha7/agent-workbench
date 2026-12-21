# Third-party components

The root [MIT License](LICENSE) applies to first-party project files. The components below retain their own upstream licenses and notices.

## Anthropic example skills

The unmodified directories under `vendor/anthropic-skills/` come from [anthropics/skills](https://github.com/anthropics/skills), commit `c82f95bc9d46711013adb11f692bcd915f559ce0`: `internal-comms`, `frontend-design`, and `webapp-testing`. Each directory includes its upstream Apache 2.0 `LICENSE.txt` and associated supporting files. Preserve these files and notices when redistributing. Review their instructions, dependencies, and host compatibility before use; they were originally written for Claude and are not automatically loaded by the studio runtime.

## OpenAI Agents SDK

The optional Python runtime depends on `openai-agents` version 0.28.0 from [openai/openai-agents-python](https://github.com/openai/openai-agents-python), MIT licensed. The package is installed separately and is not vendored. Upstream source inspected at commit `9eb4e8379f905d91c9e71cdba70f9412d36304f2`; upstream license: https://github.com/openai/openai-agents-python/blob/9eb4e8379f905d91c9e71cdba70f9412d36304f2/LICENSE. Transitive dependencies have their own licenses; inspect the installed distributions before redistribution. Exact direct version pin does not lock transitive dependencies.

The `theme-factory` directory is also copied unmodified from the same Anthropic commit and includes its Apache 2.0 license and assets. The skill was written for Claude and should be reviewed before use with other hosts.

## OpenAI plugins: Android emulator QA

`vendor/openai-plugins/android-emulator-qa` is copied unmodified from [openai/plugins](https://github.com/openai/plugins), commit `9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4`, path `plugins/test-android-apps/skills/android-emulator-qa`. Its Apache 2.0 license and bundled scripts are included. The skill suggests actions that can modify an emulator or clear logs; host and user permissions take precedence. It is not loaded by the Python runtime automatically.

## Matt Pocock's skills

`vendor/mattpocock-skills/diagnosing-bugs` and `vendor/mattpocock-skills/domain-modeling` are unmodified directories from [mattpocock/skills](https://github.com/mattpocock/skills), commit [`6634aff3416b6cd9cc6ac825ab68349096ff35eb`](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb). The upstream MIT license and copyright notice are included at `vendor/mattpocock-skills/LICENSE`. The debugging skill includes a shell template; it is not run or installed by this repository.

## Superpowers

`vendor/superpowers/systematic-debugging` and `vendor/superpowers/verification-before-completion` are unmodified directories from [obra/superpowers](https://github.com/obra/superpowers), commit [`522986dabe61efd8bee711a6ffe30df679cf6195`](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195). The upstream MIT license and copyright notice are included at `vendor/superpowers/LICENSE`. These files do not include or install the complete Superpowers plugin or its hooks. The debugging directory contains example scripts; they are not run or installed by this repository.

## Agentic Awesome Skills

`vendor/agentic-awesome-skills/architecture-decision-records` is an unmodified directory from [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills), commit [`6c536ff3a4c899e54e5a232e5d82fee3c7711369`](https://github.com/sickn33/agentic-awesome-skills/tree/6c536ff3a4c899e54e5a232e5d82fee3c7711369). Its frontmatter identifies an adaptation from rmyndharis/antigravity-skills, and its bundled MIT license credits Seth Hobson and Yudhi Armyndharis. The catalog's root MIT license and `LICENSE-CONTENT` notice are also preserved: the latter assigns original non-code content CC BY 4.0 unless a more specific upstream notice applies. Consult the individual skill's license and attribution and the catalog's source records when redistributing. This is one selected skill, not the complete catalog.
