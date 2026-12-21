# Agent plugins and integrations

A Workbench skill is a set of instructions. A plugin or host integration may also install code, tools, hooks, credentials, and network access. Adding a skill to this repository does not install or enable a plugin in any host, and the Python studio does not automatically gain those tools.

## Evaluate an integration

1. Identify your host and its current documentation. Check that the exact plugin version is supported on that host and platform.
2. Inspect the source, license and attribution, dependencies, install instructions, hooks, data flow, and requested permissions. Pin a reviewed version where the host supports it. Review any update before allowing it to run.
3. Select only the access needed for the task. Use a project-scoped installation when supported, and avoid providing credentials or private content to an integration unless authorized.
4. Verify actual discovery and tool availability in that host with a harmless task. Record what you observed, the version, and unverified behavior. Know how to disable or remove it.

Use the [plugin-evaluation skill](../skills/plugin-evaluation/SKILL.md) for a structured assessment. [Agent setup](AGENT-SETUP.md) documents the first-party skill installer, and [community skills](skill-ecosystem.md) explains the distinction between catalog entries, vendored skill text, and upstream plugins. The [third-party notice](../THIRD_PARTY.md) records bundled material and licenses.

## Bundled example: Android emulator QA

The repository contains the Android emulator QA **skill** copied from OpenAI's plugins project at a pinned commit, with its Apache 2.0 license and supporting scripts. This is not an installed plugin or a runtime tool. Review [the skill](../vendor/openai-plugins/android-emulator-qa/SKILL.md) and [its provenance](../THIRD_PARTY.md) before using it in a compatible host. Emulator actions and log collection require the user's authorization, an available emulator, and host-provided tools. A successful command or UI tree alone does not establish that a visible emulator was inspected.

## Optional Codex plugin: plugin-eval

OpenAI's [plugin-eval plugin at a pinned source revision](https://github.com/openai/plugins/tree/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/plugin-eval) describes local-first evaluation of Codex skills and plugins. It is an **external option**, not bundled, installed, executed, or tested by Workbench. Check the upstream license, source, current host requirements, and any network or model usage before following its installation instructions. Its outputs are evidence to inspect, not proof that a plugin is secure or compatible. Follow the host's supported install and removal flow; use the evaluation skill above to scope permissions before enabling tools.

## A small example

```text
Read skills/plugin-evaluation/SKILL.md. Assess the proposed integration for
my agent host and project. Identify its source and license, permissions, data
flows, compatibility evidence, and a reversible test. Do not install or run it.
```

The host must be able to read the skill file or receive it as context. The assessment does not enable the integration or authorize its network access.
