---
name: data-lineage-review
description: Trace a data field or metric from its source to its consumers and identify transformation risks.
---

# Data Lineage Review

Identify the field or metric, owner if known, decision it supports, sources, destinations, and the period in scope. Trace transformations, joins, filtering, aggregation, and schema changes through actual code or documented pipelines; mark missing links rather than guessing.

Record units, time zones, refresh cadence, data quality rules, privacy constraints, and points where records can be lost or duplicated. Use synthetic or authorized redacted examples, and avoid copying personal data into reports.

Provide a concise lineage map with evidence links, assumptions, and reconciliation checks. Run available checks on representative non-production data when permitted, and distinguish observed results from proposed checks.
