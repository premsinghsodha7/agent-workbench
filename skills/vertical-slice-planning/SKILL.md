---
name: vertical-slice-planning
description: Break a software outcome into independently verifiable delivery slices.
---

# Vertical Slice Planning

Start with the requested user outcome, acceptance criteria, constraints, dependencies, and existing architecture. Map the smallest meaningful end-to-end behavior rather than splitting work only by technical layer. Preserve the requested scope and do not assume each slice can be deployed independently.

For each slice, identify the user-visible or operational outcome, required changes across affected layers, dependencies, a concrete verification method, and any compatibility or rollout concerns. Order slices to reduce uncertainty and expose integration risks early. Mark assumptions and unknown ownership explicitly.

Present a concise plan with a first actionable slice and checks. Distinguish planned work from implemented behavior; a slice plan does not authorize deployment or external communication.
