---
name: feature-flag-lifecycle
description: Design or review a feature flag from introduction through safe removal.
---

# Feature Flag Lifecycle

Identify the intended behavior, flag owner if known, default state, target population, configuration source, and dependencies. Define behavior when flag retrieval fails and ensure server-side authorization does not depend solely on a client-controlled flag.

Plan rollout, observable health signals, rollback, expiry, and removal; identify interactions with migrations and mixed application versions. Do not enable a production flag or change targeting without authorization.

Test both flag states and relevant failure or transition cases. Report the environments and flag provider actually exercised, outstanding cleanup, and any unknown owner or expiry.
