---
name: web-security-review
description: Review a web application change for common defensive security and privacy risks.
---

# Web Security Review

Map the affected entry points, trust boundaries, assets, user roles, and sensitive data. Review authentication and authorization, input handling, output encoding, session behavior, CSRF protections, and security-relevant configuration where applicable.

Focus on concrete paths and evidence: show the affected location and impact, distinguish observed defects from hypotheses, and avoid reproducing issues against systems without authorization. Review dependencies and secret handling as relevant; never include live credentials in reports.

Propose proportionate remediations using established platform and library mechanisms, and add or run targeted regression checks when making changes. Report scope, limitations, and findings without claiming a complete security audit.
