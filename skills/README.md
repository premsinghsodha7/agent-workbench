# Skills

Read a skill when its trigger matches the task. These playbooks are deliberately independent and may be combined.

| Skill | Use when |
| --- | --- |
| [discovery](discovery/SKILL.md) | The codebase, requirement, or current behavior is unclear |
| [planning](planning/SKILL.md) | Work has meaningful dependencies, risk, or multiple stages |
| [implementation](implementation/SKILL.md) | Changing code or project artifacts |
| [verification](verification/SKILL.md) | Proving behavior or assessing a change |
| [review](review/SKILL.md) | Looking for defects, regressions, and missing evidence |
| [handoff](handoff/SKILL.md) | Work needs a durable summary or transfer |

For Codex project-scoped installation, see the [Codex workspace guide](../docs/CODEX-WORKSPACE.md). For other hosts, copy or link skills into the discovery location supported by your agent, following its documentation. Otherwise ask the agent to read a specific file. No automatic invocation is promised.

## Specialist skills

- [source-research](source-research/SKILL.md): Research a question with traceable evidence.
- [product-discovery](product-discovery/SKILL.md): Define an outcome and testable product scope.
- [system-design](system-design/SKILL.md): Design a maintainable solution within real constraints.
- [mobile-delivery](mobile-delivery/SKILL.md): Deliver mobile work with platform and device considerations.
- [accessibility](accessibility/SKILL.md): Assess and improve accessibility of a product or artifact.
- [defensive-security](defensive-security/SKILL.md): Review and improve defensive security and privacy.
- [data-analysis](data-analysis/SKILL.md): Analyze data reproducibly and communicate limitations.
- [writing-editing](writing-editing/SKILL.md): Draft and edit material for a defined audience.
- [project-coordination](project-coordination/SKILL.md): Coordinate a project without inventing commitments.
- [process-design](process-design/SKILL.md): Design a repeatable operational process.
- [learning-design](learning-design/SKILL.md): Design an actionable learning experience.
- [facilitation](facilitation/SKILL.md): Prepare a structured discussion and capture decisions.

- [release-readiness](release-readiness/SKILL.md): Prepare and verify a release without conflating a draft with publication.
- [plugin-evaluation](plugin-evaluation/SKILL.md): Assess a plugin's provenance, permissions, and host compatibility.
- [ci-diagnosis](ci-diagnosis/SKILL.md): Investigate CI queues, failures, and required checks.

- [requirements-analysis](requirements-analysis/SKILL.md): Define testable requirements and assumptions.
- [risk-assessment](risk-assessment/SKILL.md): Assess and communicate risks with evidence.
- [agent-evaluation](agent-evaluation/SKILL.md): Design reproducible agent evaluations.
- [observability-planning](observability-planning/SKILL.md): Plan actionable, privacy-aware signals.
- [stakeholder-alignment](stakeholder-alignment/SKILL.md): Map stakeholders and decision needs.
- [knowledge-handoff](knowledge-handoff/SKILL.md): Capture durable decisions and evidence.

## Community skills

See [community skill sources](../docs/skill-ecosystem.md) for bundled examples from Matt Pocock's skills, Superpowers, and Agentic Awesome Skills, plus an offline searchable index of their full upstream catalogs. Three selected skill texts can be used by the Python studio via an explicit team configuration; none are auto-installed.

## Assurance skills

- [Task decomposition](task-decomposition/SKILL.md): Map dependencies, ownership, and checks.
- [Solution assessment](solution-assessment/SKILL.md): Compare an actual result to acceptance criteria.
- [Improvement planning](improvement-planning/SKILL.md): Prioritize and verify improvements.
- [Team orchestration](team-orchestration/SKILL.md): Coordinate scoped work and integrate evidence with optional delegation.
- [Retrospective](retrospective/SKILL.md): Review evidence and propose a verifiable improvement.

## More specialist workflows

- [incident-response](incident-response/SKILL.md): Investigate an active service incident and prepare a safe, evidence-based response.
- [dependency-upgrade](dependency-upgrade/SKILL.md): Plan and verify a dependency upgrade while preserving compatibility and rollback options.
- [api-contract-review](api-contract-review/SKILL.md): Review or change an API contract for compatibility, errors, and consumer impact.
- [performance-investigation](performance-investigation/SKILL.md): Investigate a measured performance problem with reproducible benchmarks and correctness checks.
- [experiment-design](experiment-design/SKILL.md): Design or assess an experiment that can answer a product or operational question.
- [meeting-synthesis](meeting-synthesis/SKILL.md): Turn supplied meeting material into accurate decisions, action items, and open questions.
- [decision-record](decision-record/SKILL.md): Create or update a concise decision record that captures options and tradeoffs.
- [knowledge-base-curation](knowledge-base-curation/SKILL.md): Organize a knowledge base so readers can find current, evidence-backed guidance.

See [skill examples](../docs/skill-examples.md) for practical prompts and combinations.

## Software delivery skills

- [frontend-delivery](frontend-delivery/SKILL.md): Implement and verify a web interface against user journeys, design constraints, and supported browsers.
- [backend-delivery](backend-delivery/SKILL.md): Implement a backend capability with reliable data handling and clear operational behavior.
- [database-migration](database-migration/SKILL.md): Plan and verify a database schema or data migration with compatibility and recovery in mind.
- [pipeline-delivery](pipeline-delivery/SKILL.md): Create or refine a CI/CD pipeline with trustworthy checks and controlled deployment permissions.
- [infrastructure-change](infrastructure-change/SKILL.md): Plan or implement an infrastructure-as-code change with reviewable impact and recovery.
- [web-security-review](web-security-review/SKILL.md): Review a web application change for common defensive security and privacy risks.
- [software-test-strategy](software-test-strategy/SKILL.md): Choose and implement a proportionate test strategy for a software change.
- [production-readiness](production-readiness/SKILL.md): Assess operational readiness of a service or feature before an authorized release.
- [data-pipeline-delivery](data-pipeline-delivery/SKILL.md): Design or change a data pipeline with clear data contracts, quality checks, and recovery.
- [design-system-delivery](design-system-delivery/SKILL.md): Create or refine reusable interface components while maintaining accessibility and design consistency.

## Reliability, integration, and maintenance

- [threat-modeling](threat-modeling/SKILL.md): Model threats for a system or change and prioritize evidence-based defensive mitigations.
- [third-party-integration](third-party-integration/SKILL.md): Implement or review an external service integration with clear contracts and failure handling.
- [reliability-objectives](reliability-objectives/SKILL.md): Define or review service-level indicators and objectives for a user-facing service.
- [deployment-recovery](deployment-recovery/SKILL.md): Prepare a deployment recovery plan that accounts for application and data compatibility.
- [software-maintenance](software-maintenance/SKILL.md): Refactor or remove software safely while preserving externally observable behavior.
- [event-driven-delivery](event-driven-delivery/SKILL.md): Design or implement an event-driven workflow with clear delivery and recovery semantics.
- [privacy-impact-review](privacy-impact-review/SKILL.md): Assess privacy impact of a proposed data flow and suggest practical safeguards.
- [developer-experience](developer-experience/SKILL.md): Improve a contributor setup or development workflow using reproducible evidence.

## Product quality and operations

- [localization-delivery](localization-delivery/SKILL.md): Prepare or verify a product change for translation, locale formatting, and international users.
- [compatibility-assessment](compatibility-assessment/SKILL.md): Assess whether a software change remains compatible with supported clients, platforms, and stored data.
- [supply-chain-review](supply-chain-review/SKILL.md): Review software dependencies and build inputs for provenance, licensing, and defensive supply-chain risks.
- [feature-flag-lifecycle](feature-flag-lifecycle/SKILL.md): Design or review a feature flag from introduction through safe removal.
- [capacity-planning](capacity-planning/SKILL.md): Estimate and validate service capacity against an explicit workload and resource budget.
- [disaster-recovery-planning](disaster-recovery-planning/SKILL.md): Prepare and verify a recovery plan for a service or data store after a major failure.
- [requirements-traceability](requirements-traceability/SKILL.md): Connect requirements to implementation and verification evidence for a scoped change.
- [customer-feedback-synthesis](customer-feedback-synthesis/SKILL.md): Synthesize supplied user feedback into evidence-backed product themes and decisions.

## Change and operations workflows

- [flaky-test-diagnosis](flaky-test-diagnosis/SKILL.md): Investigate and reduce a nondeterministic test failure using reproducible evidence.
- [change-impact-analysis](change-impact-analysis/SKILL.md): Assess the likely impact of a proposed change on consumers, operations, and delivery.
- [software-retirement](software-retirement/SKILL.md): Plan the safe deprecation and retirement of a service, feature, or dependency.
- [cloud-cost-analysis](cloud-cost-analysis/SKILL.md): Analyze cloud resource costs and prepare evidence-backed optimization options.
- [api-documentation](api-documentation/SKILL.md): Write or update API documentation using the actual contract and behavior as evidence.
- [release-communications](release-communications/SKILL.md): Draft accurate release notes and internal rollout communications from verified changes.

## Validation and reliability

- [consumer-contract-testing](consumer-contract-testing/SKILL.md): Design and run consumer-provider contract checks for a service integration.
- [database-query-tuning](database-query-tuning/SKILL.md): Investigate a slow database query while preserving results and operational safety.
- [incident-postmortem](incident-postmortem/SKILL.md): Prepare a blameless incident postmortem from available operational evidence.
- [accessibility-testing](accessibility-testing/SKILL.md): Test a specific user journey for accessibility using available manual and automated tools.
- [ux-usability-evaluation](ux-usability-evaluation/SKILL.md): Evaluate a product journey with observable usability evidence and actionable findings.

## Delivery and operations detail

- [test-data-design](test-data-design/SKILL.md): Design safe, representative test data for a software behavior or data workflow.
- [cache-design](cache-design/SKILL.md): Design or review a cache for a specific workload and consistency requirement.
- [operational-runbook](operational-runbook/SKILL.md): Create or improve a service runbook for an actionable operational scenario.
- [vertical-slice-planning](vertical-slice-planning/SKILL.md): Break a software outcome into independently verifiable delivery slices.

## State, configuration, and upgrades

- [configuration-review](configuration-review/SKILL.md): Review application configuration and secret handling across supported environments.
- [ui-state-transitions](ui-state-transitions/SKILL.md): Design or verify a user interface with explicit states and transitions.
- [data-lineage-review](data-lineage-review/SKILL.md): Trace a data field or metric from its source to its consumers and identify transformation risks.
- [upgrade-path-verification](upgrade-path-verification/SKILL.md): Verify a software upgrade path from an existing installation, including persisted state.

## Additional verification workflows

- [concurrency-review](concurrency-review/SKILL.md): Review concurrent operations for race conditions and data consistency.
- [browser-journey-testing](browser-journey-testing/SKILL.md): Test a specified web journey in a browser and report observed behavior.
- [alert-quality-review](alert-quality-review/SKILL.md): Review an operational alert for actionable signals and useful response context.

## Service implementation workflows

- [error-handling-design](error-handling-design/SKILL.md): Design or review error handling for a specific software workflow.
- [audit-event-design](audit-event-design/SKILL.md): Design or review audit events for an application action.
- [schema-evolution](schema-evolution/SKILL.md): Plan and validate a compatible evolution of a serialized data schema.

## Data and test reliability

- [data-reconciliation](data-reconciliation/SKILL.md): Compare related datasets and investigate discrepancies using reproducible checks.
- [test-isolation](test-isolation/SKILL.md): Improve test isolation when shared state causes unreliable or order-dependent results.

## Failure and release verification

- [failure-mode-analysis](failure-mode-analysis/SKILL.md): Analyze plausible failure modes for a scoped system or change.
- [release-artifact-verification](release-artifact-verification/SKILL.md): Verify that a release artifact corresponds to its intended source and build.

## Operational investigation

- [log-investigation](log-investigation/SKILL.md): Investigate a software issue using authorized logs and related evidence.
- [dependency-mapping](dependency-mapping/SKILL.md): Map software dependencies for a scoped change or operational decision.
