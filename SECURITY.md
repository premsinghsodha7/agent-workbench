# Security policy

## Report a vulnerability privately

Please do **not** open a public issue or pull request containing an unpatched vulnerability, sensitive logs, credentials, or exploit details.

1. Open the repository's [security advisories page](https://github.com/premsinghsodha7/agent-workbench/security/advisories).
2. Select **Report a vulnerability** and submit a private report to the maintainers. GitHub private vulnerability reporting is enabled for this repository.
3. Include the affected version or commit, a concise description and impact, steps to reproduce using a safe test environment, and any relevant mitigation. Remove secrets and personal or customer data.

Please give maintainers an opportunity to investigate and coordinate a fix before public disclosure. Response times are not guaranteed; maintainers will follow up through the private report as they are able. If the reporting button is unavailable, open a public issue **without vulnerability details** only to ask for a private reporting route.

## Scope and responsible testing

Reports concerning this repository's runtime, installer, project tools, documentation, or bundled skill integrations are welcome. Test only systems and data you own or are explicitly authorized to assess. Do not access other users' data, disrupt services, or use production credentials as proof of concept.

The optional project unittest command executes project code with the operating-system user's permissions and is not a sandbox. Review [runtime limits](docs/runtime.md) before enabling tools, and use isolated test environments for untrusted code. The presence of a skill or a passing test does not establish that a project is secure.

## Maintenance

Please include the exact commit or release affected. Fixes and backports depend on maintainer availability; no support or response-time guarantee is implied.
