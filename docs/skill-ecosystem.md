# Community skills: discover, select, use

Agent Workbench includes a small, pinned selection from three community repositories. Their full collections remain available at the upstream links below. Vendored skills are **not automatically installed**. The Python studio can explicitly load the text of three selected skills through a team configuration; it does not install their plugins or supporting scripts. Use them with a host that can read the files, or follow the upstream project's current installation instructions after reviewing its permissions and dependencies.

| Source | Explore the complete project | Included here | Good starting point |
| --- | --- | --- | --- |
| Matt Pocock's skills | [Repository](https://github.com/mattpocock/skills) · [pinned source](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | [Diagnosing bugs](../vendor/mattpocock-skills/diagnosing-bugs/SKILL.md), [domain modeling](../vendor/mattpocock-skills/domain-modeling/SKILL.md) | A reproducible debugging loop or a shared domain glossary |
| Superpowers | [Repository](https://github.com/obra/superpowers) · [pinned source](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | [Systematic debugging](../vendor/superpowers/systematic-debugging/SKILL.md), [verification before completion](../vendor/superpowers/verification-before-completion/SKILL.md) | Trace a bug or check evidence before reporting completion |
| Agentic Awesome Skills | [Repository and full catalog](https://github.com/sickn33/agentic-awesome-skills) · [pinned source](https://github.com/sickn33/agentic-awesome-skills/tree/6c536ff3a4c899e54e5a232e5d82fee3c7711369) | [Architecture decision records](../vendor/agentic-awesome-skills/architecture-decision-records/SKILL.md) | Record context, alternatives, and the rationale for a decision |

The large catalog contains separately sourced skills with different license and attribution requirements. Review each skill's own metadata and its source before copying it. The included examples are not a certification of the upstream repositories or a security review of their full contents. See [THIRD_PARTY.md](../THIRD_PARTY.md) for exact commits, notices, and license details.

## Search the full upstream indexes offline

The included [community index](../catalogs/community-skills.json) records every `SKILL.md` path present under `skills/` at the three pinned commits: 39 from Matt Pocock, 15 from Superpowers, and 3,899 from Agentic Awesome Skills. It contains paths and source metadata, not the skill contents. Search it without installing anything or contacting a server:

```sh
python3 scripts/community_catalog.py debugging
python3 scripts/community_catalog.py --source superpowers verification
python3 scripts/community_catalog.py --source awesome documentation --limit 10
```

Results link to the exact upstream commit. The index is a snapshot and does not update automatically. Paths in the index are unreviewed: listing a skill does not establish its safety, license, quality, compatibility, or suitability. Review the specific upstream content and applicable license before use. This search is discovery, not installation or endorsement.

## Use a bundled skill in an agent host

1. Open the workbench and your project in a host that can access both, or supply the relevant skill directory as context. Read the skill and any referenced files first; do not execute bundled scripts without reviewing them.
2. Give the agent a concrete task, the skill path, and its allowed actions. For example:

   ```text
   Read vendor/superpowers/verification-before-completion/SKILL.md.
   Review the changes to the notes search feature, run the project's relevant
   checks if permitted, and report actual results and unverified behavior.
   Follow the user's instructions and the host's permissions.
   ```

3. Ask for evidence, inspect the result, and retain required licenses when copying. Host and user instructions take precedence over skill instructions.

To make a skill discoverable automatically, use the destination and installation process documented by your host. Avoid installing multiple copies of the same skill, and review any scripts, hooks, tool permissions, and network actions. Upstream plugin installation may include more than these vendored files and may update independently; this repository has not installed or tested those plugins.

## Use selected skills with the Python studio

The studio can load the text of one bundled skill from each source using the [community review configuration](../configs/community-review.json):

```sh
python3 studio.py --dry-run --config configs/community-review.json "Plan a design review"
```

The configuration names are `community-matt-diagnosing-bugs`, `community-superpowers-verification`, and `community-awesome-adr`. A live run requires the usual API setup. The studio sends each selected `SKILL.md` as instruction text; it does not install plugins, load supporting files, execute bundled scripts, or provide tools beyond those explicitly enabled for the run. Some upstream instructions assume additional capabilities; agents must report those limitations rather than claim they used unavailable tools. These instructions do not override the user's request or host permissions.

The complete upstream catalogs are not integrated into the runtime. To use a different external skill, read it through a compatible agent host as described above, or add and review a separate adapter.

## Further sources

- [Agent Skills specification](https://github.com/agentskills/agentskills): format and compatibility guidance.
- [Anthropic skills](https://github.com/anthropics/skills): examples including communication, design, and testing; selected files are already vendored here.
- [OpenAI plugins](https://github.com/openai/plugins): independently licensed plugins and skills; Android emulator QA is already vendored here.

Review licenses per directory and host compatibility before importing additional material. Project popularity does not establish the quality or safety of every skill.

## Research notes: choosing future imports

- The [Agent Skills specification](https://agentskills.io/specification) defines the portable folder and metadata format; individual hosts still decide discovery and execution behavior.
- [OpenAI's plugins repository](https://github.com/openai/plugins) is the current upstream for Codex examples. The older [openai/skills catalog](https://github.com/openai/skills) identifies itself as deprecated and points to plugins; individual skill licenses still need review.
- [Anthropic's skills catalog](https://github.com/anthropics/skills) and [Superpowers](https://github.com/obra/superpowers) provide additional examples. Some selections are already vendored here with pinned provenance; do not assume all their contents share one license or are installed by this project.

The new first-party playbooks are original MIT-licensed work. These links are references, not an assertion that additional upstream skills were copied, audited, or tested. Before adding a third-party skill, inspect its exact license, source, dependencies, scripts, host assumptions, and permissions, then record attribution and a pinned revision.

For additional lifecycle patterns, [Microsoft's agentic SDLC starter](https://github.com/microsoft/agentic-sdlc-starter) illustrates repository-based context and staged prompts, while [Microsoft's skills catalog](https://github.com/microsoft/skills) contains technology-specific examples. These are research references only; no files from either source were imported or tested here. Review exact licenses, dependencies, and host permissions before any future import.

Additional public references for future review include [OWASP ASVS](https://github.com/OWASP/ASVS) for application security verification and the [Google SRE book](https://sre.google/sre-book/table-of-contents/) for reliability and operations. These are links for further reading; their content is not vendored by this change. Verify each source's terms before reuse.
