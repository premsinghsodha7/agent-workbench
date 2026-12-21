---
name: compatibility-assessment
description: Assess whether a software change remains compatible with supported clients, platforms, and stored data.
---

# Compatibility Assessment

Identify the changed contract and the project's actual support matrix, consumers, deployment sequence, persisted data, and versioning policy. Distinguish documented support from assumptions and identify where old and new versions coexist.

Compare behavior at relevant boundaries such as APIs, schemas, configuration, dependencies, browser or device capabilities, and offline data. Propose a compatible transition, fallback, or explicit migration when needed; do not silently expand or drop supported versions.

Run representative compatibility checks when the necessary environments are available and report exact versions, observed results, untested combinations, and any migration or release coordination required.
