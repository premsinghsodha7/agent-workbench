# Agent Workbench Studio: hosted, sign-in-free bridge

## Product

A hosted product where a person connects several external model providers at once, designs an agent workplace with roles and reusable skills, assigns tasks, routes work among their selected models, and reviews execution. No sign-in, local model, local companion, or provider credentials managed by the product operator are required.

A user's workplace, configured connections, credentials, run state, outputs and learning notes exist only in the open browser tab's memory. Reloading or closing the tab loses them. The server is a stateless request bridge: it receives the necessary key and request data over TLS for the duration of a provider call and must not persist them or deliberately log them. Limited security metadata, including IP-based rate-limit counters, may be processed for abuse protection; keys, prompts, workflows and outputs must not be stored. The product cannot truthfully promise that a cloud host, browser extensions, crash reporting, proxies, or providers retain nothing; their own logging, billing and data-handling policies apply. Users must be told their key passes through the bridge and avoid sending unauthorized data. A compromised site, browser or backend can expose any key supplied to it.

Each role can use a different provider/model, and graph dependencies determine handoffs. The user can review the task, providers, selected models and potential cost before running. An explicit model/complexity routing policy is advisory, shows its reasoning, and does not invent access, price or capabilities. User-selected models control what is available to the router. Model-list results do not guarantee inference access or compatibility.

Learning in the no-storage design is session-only: users may supply feedback and see suggested changes. It cannot persist across reloads or silently train model weights. Role, permission, plugin or routing changes suggested by models require user approval. User input, task content, provider responses and plugin data are untrusted, not permission to execute actions. Executable plugins need a separate isolation, permissions, approval and revocation design; none should be claimed until implemented.

## Execution and safety

The browser coordinates the active run; closing it stops orchestration but cannot guarantee an in-flight provider call was cancelled or not billed. Explicit run and node states should show failures, stopped work and uncertain in-flight outcomes. A production bridge must constrain input size, request duration and external destinations, reject arbitrary URLs, avoid returning raw upstream errors, and support abuse controls. Origin checks are not authentication; without accounts the service must not claim user identity or durable private isolation. Keys must never enter URLs, browser storage, exports, logs or error messages. Provider and infrastructure settings can independently record metadata; disable application logging and review host logging before deployment.

## First implementation

Use the existing GitHub Pages domain for static frontend and a **separate** Cloudflare Worker for the stateless bridge, subject to actual account access, operational/privacy configuration, and any plan costs. Existing portfolio chat resources are unrelated and must not be reused or modified. OpenAI and Anthropic use their documented HTTPS model and inference APIs. AWS Bedrock can use Bedrock API bearer keys and a user-selected region; model discovery and runtime support must be verified with real permissions. No arbitrary AWS endpoints or unauthenticated execution of plugins.

The workflow planner, router and provider adapters in this directory are standalone building blocks. They do not provide hosted identity, secure deployment, or production privacy guarantees. No cloud deployment or live paid call is implied by their presence.
