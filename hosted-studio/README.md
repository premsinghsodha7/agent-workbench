# Hosted Studio — session-only bridge (development)

This is an **unconfigured development implementation**, not the previously deployed loopback preview. It has no sign-in, no local model, no local companion and no application database. The browser can connect multiple providers in one tab, create roles and a branching workflow, select models per role, review the destinations, and run. OpenAI, Anthropic and Amazon Bedrock adapters are implemented against documented HTTP APIs. Bedrock requires a Bedrock API bearer key and one of the listed regions; model access and real provider behavior have not been verified.

The browser keeps keys, task, agents, results and learning notes in session memory. It does not deliberately use cookies, localStorage, IndexedDB or a server workspace. On page exit/reload the app attempts to clear state, but browser/OS internals, extensions, crashes and snapshots are outside its control. The bridge receives each key and task over TLS for the individual request. It has no application logging or persistence. Limited security metadata such as IP-based rate-limit counters is permitted for abuse protection; keys, prompts, workflows and outputs must not be stored. The cloud provider, network infrastructure and model providers may collect operational metadata or retain content according to their own policies. No absolute zero-retention claim is warranted without reviewing those services and their account configuration.

Current learning is editable session context, not autonomous training or durable learning. Routing is an explicit keyword/length heuristic using user-selected tiers; it is not an objective measurement of model quality, access, cost, or task difficulty. Roles execute sequentially in dependency order and model outputs are untrusted. Plugin execution, external actions, managed credentials, unattended/background runs and persistence are not implemented. A stopped in-flight call may still complete or incur charges.

## Run tests

```sh
node --test hosted-studio/tests/*.test.mjs
node hosted-studio/tests/ui-harness.mjs
```

The UI harness is loopback-only, accepts keys beginning with `test-`, uses synthetic provider responses, and is **never** a production server. It prints a temporary URL. Do not use a real key. `web/config.mjs` is empty in the source frontend; it cannot connect until a reviewed deployment configures an HTTPS bridge. The HTML CSP deliberately permits only same-origin connections until the build adds the exact bridge origin.

## Deployment readiness — not yet deployed

- Choose a separate Cloudflare Worker name and account; do not reuse the portfolio assistant Worker or its database. Confirm plan, billing, domain and operator authorization.
- Configure `ALLOWED_ORIGIN` to the exact HTTPS frontend origin, and configure a `RATE_LIMITER` binding. The Worker entry point returns 503 without it or a Cloudflare client IP. Limits are approximate and location-scoped; they are not authentication or a global spending cap. Users sharing an IP may share limits. Cloudflare's rate-limiting service necessarily processes request metadata such as IP and counters; review its handling and disclose it. No app-level logging should be enabled.
- Inspect Cloudflare Workers Logs, invocation logs, traces, Logpush, WAF, analytics and retention settings in the real account. Disabling application logs does not guarantee that Cloudflare or providers store nothing. Publish a truthful privacy notice and obtain any needed consent. Do not deploy while that claim is unresolved.
- Once the actual HTTPS Worker origin is verified, run `node hosted-studio/scripts/build-site.mjs https://YOUR-WORKER.example /path/to/empty/output`. The build inserts that exact origin into the public config and `connect-src` CSP, and includes the frontend’s shared modules. It rejects non-HTTPS origins and nonempty output directories. Do not insert credentials or use a broad wildcard.
- Independently review the public anonymous proxy for abuse, concurrency, input limits, secret handling and rate-limit limitations; test two separate synthetic users concurrently and browser closure behavior on the actual host. Then test real providers only with specific approval and user-supplied credentials.

Reference: [Cloudflare rate limiting](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/), [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/), [OpenAI model list](https://developers.openai.com/api/reference/resources/models/methods/list), [Anthropic model list](https://platform.claude.com/docs/en/api/models/list), [Bedrock API keys](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html).
