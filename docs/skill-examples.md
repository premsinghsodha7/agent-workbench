# Skill examples

Pick the smallest set relevant to the task. Install selected first-party skills with the [setup guide](CODEX-WORKSPACE.md), or ask a host to read the linked files directly. A skill is guidance: it does not grant tools, start an agent, or authorize external actions.

| Outcome | Skills | Example request |
| --- | --- | --- |
| Diagnose a slow screen | [performance-investigation](../skills/performance-investigation/SKILL.md), [verification](../skills/verification/SKILL.md) | “Measure the launch path on the available device, identify a bottleneck, implement a scoped fix, and compare correctness and timing.” |
| Upgrade a library | [dependency-upgrade](../skills/dependency-upgrade/SKILL.md), [api-contract-review](../skills/api-contract-review/SKILL.md) | “Upgrade the HTTP client to the requested version; check migration notes, consumers, and relevant tests.” |
| Respond to a service incident | [incident-response](../skills/incident-response/SKILL.md), [project-coordination](../skills/project-coordination/SKILL.md) | “Use the supplied logs to summarize impact, likely causes, safe containment options, and missing evidence.” |
| Evaluate a product change | [experiment-design](../skills/experiment-design/SKILL.md), [decision-record](../skills/decision-record/SKILL.md) | “Design a test of the onboarding change and document the decision criteria, guardrails, and limitations.” |
| Turn notes into a usable handoff | [meeting-synthesis](../skills/meeting-synthesis/SKILL.md), [knowledge-base-curation](../skills/knowledge-base-curation/SKILL.md) | “Summarize these notes, mark unknown owners, and suggest where the decisions belong in our existing handbook.” |


## Across a software lifecycle

| Stage | Skills | Example request |
| --- | --- | --- |
| Build the web experience | [frontend-delivery](../skills/frontend-delivery/SKILL.md), [design-system-delivery](../skills/design-system-delivery/SKILL.md) | “Implement the account settings screen using our components and verify mobile, desktop, and keyboard flows.” |
| Build the service | [backend-delivery](../skills/backend-delivery/SKILL.md), [api-contract-review](../skills/api-contract-review/SKILL.md) | “Add the requested endpoint, preserve existing clients, and test success, authorization, and errors.” |
| Evolve data safely | [database-migration](../skills/database-migration/SKILL.md), [data-pipeline-delivery](../skills/data-pipeline-delivery/SKILL.md) | “Plan a compatible schema change and verify the migration with representative test data.” |
| Verify and secure | [software-test-strategy](../skills/software-test-strategy/SKILL.md), [web-security-review](../skills/web-security-review/SKILL.md) | “Review this change's risks and add focused regression checks for the affected trust boundary.” |
| Ship and operate | [pipeline-delivery](../skills/pipeline-delivery/SKILL.md), [infrastructure-change](../skills/infrastructure-change/SKILL.md), [production-readiness](../skills/production-readiness/SKILL.md) | “Prepare a reviewable deployment plan with checks, operational signals, and a recovery plan.” |

The [mobile-delivery](../skills/mobile-delivery/SKILL.md) skill complements these workflows when the product includes a mobile client. Select only relevant skills for your project and host.

Example prompts request work within the host's existing permissions. Inspect changes and actual verification results before making consequential decisions.

## More lifecycle scenarios

- **Plan security early:** “Use [threat-modeling](../skills/threat-modeling/SKILL.md) and [privacy-impact-review](../skills/privacy-impact-review/SKILL.md) to map the proposed account flow and prioritize verifiable controls.”
- **Integrate a provider:** “Use [third-party-integration](../skills/third-party-integration/SKILL.md) and [event-driven-delivery](../skills/event-driven-delivery/SKILL.md) to build a testable webhook consumer; do not call the live provider.”
- **Operate a service:** “Use [reliability-objectives](../skills/reliability-objectives/SKILL.md) and [deployment-recovery](../skills/deployment-recovery/SKILL.md) to propose indicators and a recovery plan from our existing telemetry.”
- **Maintain the codebase:** “Use [software-maintenance](../skills/software-maintenance/SKILL.md) and [developer-experience](../skills/developer-experience/SKILL.md) to simplify the onboarding workflow and verify the change.”

## Quality and operations examples

- “Use [requirements-traceability](../skills/requirements-traceability/SKILL.md) to map the requested changes to checks, and [customer-feedback-synthesis](../skills/customer-feedback-synthesis/SKILL.md) to identify unresolved user needs.”
- “Use [localization-delivery](../skills/localization-delivery/SKILL.md) and [compatibility-assessment](../skills/compatibility-assessment/SKILL.md) to assess the existing checkout flow across supported locales and devices.”
- “Use [supply-chain-review](../skills/supply-chain-review/SKILL.md) and [feature-flag-lifecycle](../skills/feature-flag-lifecycle/SKILL.md) to review this rollout without enabling it.”
- “Use [capacity-planning](../skills/capacity-planning/SKILL.md) and [disaster-recovery-planning](../skills/disaster-recovery-planning/SKILL.md) to prepare a testable operations plan using our actual traffic data.”

## Change and operations examples

- “Use [change-impact-analysis](../skills/change-impact-analysis/SKILL.md) and [api-documentation](../skills/api-documentation/SKILL.md) to assess the proposed API change and update its examples.”
- “Use [flaky-test-diagnosis](../skills/flaky-test-diagnosis/SKILL.md) to investigate the intermittent CI failure with bounded repetitions.”
- “Use [cloud-cost-analysis](../skills/cloud-cost-analysis/SKILL.md) and [software-retirement](../skills/software-retirement/SKILL.md) to prepare a reviewable migration and retirement proposal.”
- “Use [release-communications](../skills/release-communications/SKILL.md) to draft release notes from the merged changes; do not publish them.”

## Validation and reliability examples

- “Use [consumer-contract-testing](../skills/consumer-contract-testing/SKILL.md) to test the changed endpoint against representative client expectations.”
- “Use [database-query-tuning](../skills/database-query-tuning/SKILL.md) to investigate the slow query in a safe test environment and verify equivalent results.”
- “Use [accessibility-testing](../skills/accessibility-testing/SKILL.md) and [ux-usability-evaluation](../skills/ux-usability-evaluation/SKILL.md) to assess the checkout journey and report what was actually tested.”
- “Use [incident-postmortem](../skills/incident-postmortem/SKILL.md) to draft a timeline and follow-ups from these supplied incident notes.”

## Delivery and operations details

- “Use [vertical-slice-planning](../skills/vertical-slice-planning/SKILL.md) to break the requested search feature into end-to-end slices with checks for each.”
- “Use [test-data-design](../skills/test-data-design/SKILL.md) to create synthetic boundary cases for the import pipeline and explain each expected result.”
- “Use [cache-design](../skills/cache-design/SKILL.md) to review freshness, tenant isolation, and failure handling for our existing cache.”
- “Use [operational-runbook](../skills/operational-runbook/SKILL.md) to draft recovery steps for the supplied alert, marking untested commands.”

## State and upgrade examples

- “Use [configuration-review](../skills/configuration-review/SKILL.md) to check the service's configuration precedence and missing-secret behavior with synthetic values.”
- “Use [ui-state-transitions](../skills/ui-state-transitions/SKILL.md) to implement and test loading, retry, and cancellation for this screen.”
- “Use [data-lineage-review](../skills/data-lineage-review/SKILL.md) to trace the reported metric from source records to the dashboard.”
- “Use [upgrade-path-verification](../skills/upgrade-path-verification/SKILL.md) to test an existing installation's migration using isolated representative data.”

## Verification examples

- “Use [concurrency-review](../skills/concurrency-review/SKILL.md) to inspect duplicate requests and write a deterministic regression test.”
- “Use [browser-journey-testing](../skills/browser-journey-testing/SKILL.md) to exercise checkout in a safe test environment.”
- “Use [alert-quality-review](../skills/alert-quality-review/SKILL.md) to assess this alert and its runbook without changing production.”

## Service implementation examples

- “Use [error-handling-design](../skills/error-handling-design/SKILL.md) to review retry and user-facing error behavior.”
- “Use [audit-event-design](../skills/audit-event-design/SKILL.md) to plan auditable account changes with synthetic test data.”
- “Use [schema-evolution](../skills/schema-evolution/SKILL.md) to assess compatibility of this event payload change.”

## Data and test reliability examples

- “Use [data-reconciliation](../skills/data-reconciliation/SKILL.md) to compare these synthetic source and target records.”
- “Use [test-isolation](../skills/test-isolation/SKILL.md) to investigate this order-dependent test failure.”

## Failure and release examples

- “Use [failure-mode-analysis](../skills/failure-mode-analysis/SKILL.md) to assess this service change using the available evidence.”
- “Use [release-artifact-verification](../skills/release-artifact-verification/SKILL.md) to compare this artifact with the intended build without publishing it.”

## Operational investigation examples

- “Use [log-investigation](../skills/log-investigation/SKILL.md) to analyze these redacted logs and identify missing evidence.”
- “Use [dependency-mapping](../skills/dependency-mapping/SKILL.md) to map dependencies of the proposed deployment.”
