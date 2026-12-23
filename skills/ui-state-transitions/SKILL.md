---
name: ui-state-transitions
description: Design or verify a user interface with explicit states and transitions.
---

# Ui State Transitions

Identify the user action, source of state, asynchronous dependencies, and existing platform conventions. Map the relevant states such as initial, loading, content, empty, error, and retry; include editing, cancellation, or offline states only when applicable.

Define transitions and what happens to user input when requests fail, are retried, or complete out of order. Check lifecycle and navigation behavior, accessibility announcements and focus where relevant, and whether state belongs locally or in a shared source of truth. Do not replace the project's state framework without a reason.

Implement or test observable transitions with deterministic fakes or fixtures where appropriate. Report which device, browser, and real network conditions were exercised; a component test alone does not prove the full user journey.
