---
name: data-pipeline-delivery
description: Design or change a data pipeline with clear data contracts, quality checks, and recovery.
---

# Data Pipeline Delivery

Identify source and destination, ownership, schema, refresh expectations, volume, and data sensitivity. Trace lineage and define expected behavior for late, duplicated, malformed, or missing records. Minimize data access and retain only what the task requires.

Implement the smallest compatible change with validation, retry and idempotency behavior appropriate to the pipeline. Protect credentials and access controls; avoid touching production data or backfilling without authorization.

Test representative valid and invalid records, transformations, and restart behavior where feasible. Report freshness, completeness, reconciliation results, untested source systems, and limitations rather than assuming a successful job guarantees correct data.
