# Progress and verification

## Delivered

- FastAPI gateway with constant-time token authentication, bounded input validation, safe upstream failures and read-only request retries.
- Two real versioned Conductor workflows, four official SDK Python workers, bounded task retries/timeouts, and PostgreSQL persistence/search.
- Next.js/TypeScript/Tailwind dashboard with shadcn-style Radix button, definitions/DAG/JSON, execution history, live task inspection and truthful infrastructure observations.
- Private Compose deployment, non-root application images, locked dependencies, HTTP-only sessions, explicit origin checks and configurable secure cookies.
- Smoke, unit, browser and crash-recovery tests; GitHub Actions; architecture/setup/deployment documentation and real screenshots.

## Verified locally — October 19, 2026

- All five Compose services built and started successfully.
- 13 backend tests passed (one dependency deprecation warning from Starlette's httpx TestClient integration).
- Frontend strict TypeScript check passed.
- Docker and native macOS Next.js production builds passed. An initial native build cache retained a sandbox error; moving that cache aside resolved it.
- Real engine smoke tests passed: success (one analysis attempt), fail-once recovery (two), failure exhaustion (three), manual retry, termination, and status-filtered search.
- Playwright Chromium tests passed: protected API/origin checks and full browser sign-in → real fail-once execution → task output → definition explorer → infrastructure → mobile layout. No browser page errors.
- Worker recovery tests passed: queued work survived stopped workers; an in-flight diagnostic recovered after SIGKILL through engine timeout/retry; completed history persisted across a Conductor restart.
- Four SDK task workers have actual recent Conductor poll observations.
- Desktop/mobile screenshots reviewed and saved under docs/screenshots.
- Dependency installation reported zero npm audit vulnerabilities at installation time.

## Live AI blocker

Exactly one authorized Gemini test was made with synthetic incident text. Workflow `393023a2-2064-4b37-a3e3-6f616de5cebe` normalized its input and failed in the Gemini task with a provider `ClientError`. No automatic provider/task retries were made. The original error was sanitized; the precise credential/model/quota cause was not retained. Gemini was disabled again afterward. A valid provider configuration and authorization for another request are required to verify a successful AI result. Mocked structured-result validation is covered, but does not substitute for live verification.

## Deployment boundaries

At the initial delivery checkpoint, no remote was configured. The Orchestra AI repository is now pushed to GitHub and Actions verification has started; no public deployment has been performed. The locally built Compose deployment is the verified deployment target. Production security/backup/HA requirements and feature scope are documented in README.md and DEPLOYMENT.md.

## Checkpoints

- `c676a0f`: initial full implementation and deterministic execution verification.
- Final verification/docs/fixes checkpoint follows this report; consult `git log` for its hash.

## Orchestra AI rename and Render preparation

- Renamed product UI, page metadata, API title, npm package and Compose project to Orchestra AI.
- Preserved the original local PostgreSQL volume during the Compose rename; real history remains available.
- Replaced the Gemini credential in ignored `.env`; no new provider request has been made.
- Added runtime hosted/local labels, Render private DNS configuration, secure cookies and Render-origin validation.
- Added `render.yaml`: dashboard, private API/engine, worker group and private managed PostgreSQL. Paid resources have not been provisioned.
- Render's official JSON schema and cross-resource references validate; hosted Conductor image builds successfully.
- Private GitHub repository created: https://github.com/VarunTx/orchestra-ai. Source pushed successfully at commit `e366693`; GitHub Actions verification started.
- Render account connection and its concrete hosting cost approval are still needed before provisioning.

## Zero-cost public demo — October 19, 2026

- User required no hosting charges and authorized switching away from Render. Render account connection and My Workspace selection succeeded earlier, but Dashboard browser access remains blocked by saved permissions. No bypass was attempted and no Render resources were provisioned.
- Confirmed Render's prepared multi-service Blueprint uses paid resources. Do not apply it under the current zero-cost requirement.
- Started accountless Cloudflare Quick Tunnel to the existing Docker Desktop web service. No new cloud account/payment method or paid resource was created.
- Public demo: https://tagged-uni-sphere-psychological.trycloudflare.com . This is temporary public access to the Mac, NOT independent cloud hosting. Mac, Docker and tunnel must stay running; hostname changes on tunnel recreation.
- Set exact public allowed origin and Secure/HttpOnly session cookies; kept Gemini disabled. No Gemini request was made.
- Verified public HTTPS returns 200, unauthenticated API access returns 401, authenticated definitions load, and session cookie is Secure and HttpOnly.
- Both existing Playwright tests passed through the public URL (9.2 seconds), including real diagnostic execution with fail-once retry, deterministic task output, definitions, actual worker polling, and mobile layout. Screenshots refreshed by those tests.
- Added docs/FREE_DEMO.md with login, lifetime limitations and stop/restart instructions. Permanent free cloud hosting remains blocked on a suitable provider account/capacity; this demo does not satisfy that part of the original hosting request.

## Temporary tunnel repair — October 19, 2026

- The initial demo hostname stopped resolving. Cloudflared logged `Unauthorized: Tunnel not found` while the local application remained healthy (HTTP 200).
- Restarted the tunnel and replaced the stale public origin in ignored `.env`; restarted only the web service.
- Replacement: https://harvest-transmit-jelsoft-trades.trycloudflare.com . Verified public HTTP 200, unauthenticated API rejection, secure-cookie token login and authenticated workflow definitions. No paid resources or AI calls.
- Updated FREE_DEMO.md. Quick Tunnel availability is not guaranteed even when the local container is running; permanent hosting remains unresolved.

## Independent free hosting investigation — October 19, 2026

- User requested hosting independent of the Mac, with no domain purchase and no charges.
- Current official Hugging Face docs require a paid plan for new Docker compute Spaces, so that is not a zero-cost alternative.
- Railway documents a no-card new-user trial with $5 credit, up to 30 days, five services per project and 1 GB RAM limits. This is a candidate for the requested short demo, not a permanent free-hosting guarantee. Trial eligibility, actual available limits and reduced-memory Conductor operation still need verification.
- Made the Railway connector installation option available. No Railway resources created and no paid subscription authorized. Deployment is blocked on account connection/eligibility; retain Gemini disabled and do not upgrade to a paid plan.
- References: https://docs.railway.com/pricing/free-trial ; https://docs.railway.com/pricing/faqs ; https://huggingface.co/docs/hub/en/spaces-overview

## Railway staged deployment — October 19, 2026

- Railway connected as VarunTx. Dashboard verified a fresh trial: 30 days or $5 remaining.
- Created private project Orchestra AI (`68e2641a-a387-4bcf-9307-e25eadebe42f`), production environment (`b0275afe-d627-48e4-b265-3a12b3d1e8f7`), five empty services, and dashboard domain `web-production-95d5e.up.railway.app`.
- Staged 83 changes: GitHub sources pinned at `1c0ce19`, Docker roots, bounded memory/CPU, private service references, 500 MB PostgreSQL volume, generated database password, existing workspace token, secure cookie/exact origin, hosted labels, and Gemini disabled (no Gemini key uploaded).
- Conductor staged with 512 MB JVM heap and 1 GB memory cap; runtime suitability remains unverified. Trial credit duration is usage-dependent and no uptime duration is promised.
- Final accept-deploy call was declined: tool returned "Cancelled — the user did not approve this action. No changes were made." No workaround attempted. Staged changes have not been committed or tested remotely. User approval/application is required to continue deployment.

## Railway live verification — October 19, 2026

- User applied the staged deployment in Railway and requested final verification.
- All five services report SUCCESS: PostgreSQL, Conductor, FastAPI, official SDK workers and Next.js dashboard. No source fixes or plan upgrades were needed.
- Working public URL: https://web-production-95d5e.up.railway.app . This runs independently of the Mac and the Cloudflare Quick Tunnel.
- Verified public HTTPS 200, unauthenticated API 401, existing-token login, Secure/HttpOnly cookie and authenticated workflow definitions.
- Both Playwright tests passed against Railway (12.6 seconds), covering login, real fail-once diagnostic execution/retry, deterministic task output, definitions/DAG, four actual worker poll observations and mobile layout. Verified workflow `e0cd86c0-7121-4223-9db4-70767cafc0a1` COMPLETED on Railway.
- Screenshots refreshed from the Railway browser run. Gemini remains disabled; no AI provider request or paid plan upgrade occurred. Hosting consumes the account's trial credit and is not permanently free.
- Added docs/RAILWAY.md for operation, security, source pinning and credit/retention limits. Earlier tunnel-only and staged-deployment blockers above are historical and superseded by this successful deployment.

## Agent engineering harness — October 20, 2026

- Added project-scoped OpenCode definitions; no application code, dependencies or runtime configuration changed.
- `.opencode/skills/workflow-safety/SKILL.md` and `.opencode/skills/enterprise-security/SKILL.md` encode the Conductor/retry/billing rules and the authentication/tenant/secrets rules already implemented in `backend/app/` and `frontend/app/api/`.
- `.opencode/commands/verify.md` and `.opencode/commands/review.md` add `/verify` (pytest, typecheck, production build, gated local Playwright) and `/review` (diff review over regressions, contracts, security, tests, scope).
- `docs/ARCHITECTURE.md` documents the Compose topology, request path, workflow/task contracts, trust boundaries and configuration as implemented. It records that the system is single-tenant with one shared token and that `storage` health is not independently probed.
- Discoverability verified through the local OpenCode 2.1.1 API: `/api/skill` lists 42 skills including `workflow-safety` and `enterprise-security`; `/api/command` lists `verify` and the project `review` command replacing the built-in one.
- Not executed in this change: no deployment, no Railway mutation, no Gemini/provider call, no destructive recovery test.

## Personal developer control plane — October 20, 2026

- Added an application-owned PostgreSQL database (`orchestra`) with SQL migrations in `backend/app/migrations/`, created on API startup and kept out of Conductor's schema. New tables: clusters, projects, environments, services, deployments, connectors, observations, incidents, incident_events, alerts, notifications, audit_log, sessions, app_settings.
- Implemented project/environment/service/cluster/deployment CRUD, dashboard aggregates, observation history and audit logging through authenticated APIs. Every list and mutation is exercised by tests.
- Implemented a real monitoring collector inside the API process: advisory-lock single-runner, per-service intervals and timeouts, SSRF-guarded HTTPS checks with no redirects, failure/recovery thresholds, bounded history and retention pruning. Verified against the running stack: a service with a 15 s interval produced two observations with no manual check and no browser session.
- `unknown` outcomes (blocked target, DNS failure) never change service status and never open incidents; a test covers this distinction.
- Implemented incidents with a partial unique index preventing duplicates, append-only event trail, acknowledgment, notes, manual resolution and automatic resolution on recovery.
- Implemented webhook alerts with severity filters, cooldowns, per-delivery records and SSRF validation of targets.
- Implemented connectors: Railway GraphQL inventory, GitHub REST (repository, commits, workflow runs → deployments) and an agent ingest endpoint for local Docker. Credentials are AES-GCM sealed at rest and never returned by the API; rotation and redaction are tested.
- Replaced the browser-held shared token with an opaque server-side session (`cp_session`, HTTP-only, SameSite=strict) exchanged from the owner password or the master API token. Sessions are revocable, expire, and are pruned. Login attempts are rate-limited.
- Extended the Conductor surface with an engine-wide definition catalog and a read-only schedule view. `PROGRESS` records engine 3.33.0-rc13; schedules returned an empty list, so no schedule was created or claimed.
- Rebuilt the frontend around a shared shell: Overview, Projects (list/new/detail), Clusters, Services, Deployments, Executions, Workflows, Incidents (list/detail), Integrations and Settings. Existing execution/workflow/infrastructure panels are reused inside the shell rather than rewritten.

### Verified in this milestone (local Compose only)

- `docker compose run --rm --no-deps -v backend:/app api python -m pytest tests -q` → **29 passed** (1 pre-existing Starlette deprecation warning). Includes the deterministic end-to-end cycle: register project → register service → healthy → failing check → incident with evidence → recovery → automatic resolution, plus SSRF, secret sealing, credential redaction, alert dedupe/cooldown, connector rotation and validation failure, migration idempotency, login rate limiting and agent authentication.
- `npm --prefix frontend run typecheck` → clean; `npm --prefix frontend run build` → compiled, 17 routes.
- `npm --prefix frontend run test:e2e` → **3 passed in 10.0 s** against the live stack: unauthenticated API/origin rejection; project registration, real check, incident and recovery through the UI; real Conductor fail-once execution, task inspection, definitions and worker polls; mobile layout without horizontal overflow.
- `scripts/smoke.py` → PASS for success, fail-once retry, retry exhaustion, manual retry, termination and search filtering against the real engine.
- `/api/infrastructure` → storage `connected` (1 ms probe), engine `connected` (3 ms), four workers `polling`.
- Screenshots `overview.png`, `project.png`, `incident.png`, `execution.png`, `infrastructure.png`, `mobile.png` were regenerated by those browser runs, not from fixtures.

### Not verified — do not treat as complete

- Railway connector: inventory query implemented, but no Railway token was available, so validation, pagination and inventory mapping are unverified. Railway exposes no per-service health through that query, so provider health is not mapped to service status.
- GitHub connector sync was not executed against api.github.com with a token; only the adapter code and its error/rate-limit paths exist.
- `scripts/docker_agent.py` was not run end-to-end; the ingest endpoint it calls is covered by a test using a simulated agent token.
- Gemini remains disabled and unverified; no paid request was made.
- No deployment, Railway resource change, remote push or destructive recovery test was performed.

## Orkes-parity engine profile, telemetry and free hosting — October 20, 2026

- Reworked `infra/conductor.properties` to the Orkes *Production Deployment* "PostgreSQL stack (simplest)": Postgres for db/queue/external payload/indexing, **Valkey 8.1 for the execution lock**, sweeper (8 threads, 2 s poll, batch 2), system task workers (20 threads / 20 polls), and explicit payload thresholds (5 MB spill / 10 MB hard limit per workflow, 3 MB / 10 MB per task, 256 KB variables).
- Added a `valkey` service; Conductor now waits for its health before starting. Verified: engine healthy in 10 s and the full real-engine smoke suite passed with the Redis lock active.
- Disabled the Elasticsearch health indicator (`management.health.elasticsearch.enabled=false`). Before this, `/actuator/health` reported **DOWN** while the engine was healthy, because indexing is PostgreSQL-native. After a restart it reports **UP** with db/disk/ping/ssl components.
- Added `telemetry.py`: parses Conductor's Micrometer output at `/actuator/prometheus`, sums workflow failure counters by status, successful starts, in-flight tasks, mean task execution, mean queue wait, JVM heap and uptime; adds per-task queue depth from `GET /api/tasks/queue/size`. Exposed as `/api/infrastructure` → `engine.telemetry`, rendered in a new "Engine telemetry" panel on the Workflows page. Missing series render as `—`, never zero.
- Verified live telemetry after a smoke run: `workflow_failures {FAILED: 2, TERMINATED: 1}`, 4 successful starts, mean task execution 29.0 ms, mean queue wait 1078.7 ms, heap 205/1024 MB, per-queue depths 0, poll counters per managed task.
- Added Conductor **task domains**: `TASK_DOMAIN` starts executions with `taskToDomain: {"*": "<domain>, NO_DOMAIN"}` (documented fallback) and `WORKER_DOMAIN` binds a fleet to a domain via the SDK's `domain=` parameter. Verified by running the smoke suite with `TASK_DOMAIN=production` and no domain-specific fleet: every workflow completed through the `NO_DOMAIN` fallback.
- Added the free-VM deployment kit: `compose.prod.yaml` (memory limits, log rotation, Caddy behind a `public` profile), `Caddyfile`, `scripts/deploy_wizard.sh` (7 guided stages), `scripts/backup.sh` and `scripts/restore.sh`, plus `docs/DEPLOY_FREE.md` with the licence/cost table and Oracle caveats.
- Verified backup and restore locally: both databases dumped (56 KB conductor, 16 KB orchestra), `gzip -t` passed, restore into `orchestra_restore` produced 1 project, 2 services and 1 migration row, then the drill database was dropped. No live data was touched.
- Fixed a real responsive defect the new panels exposed: a wide table widened the page to 412 px at a 390 px viewport. `.content` now clips horizontal overflow so wide tables scroll inside `.table-scroll` instead of moving the page. The mobile Playwright assertion passes again, and `docs/screenshots/workflows.png` now captures the catalog plus engine telemetry.

- Added controlled workflow-definition registration (`POST /api/workflows/definitions` + a validated editor on the Workflows page). Validation accepts only worker-backed `SIMPLE` tasks, rejects `HTTP`/`EVENT`/`SUB_WORKFLOW`, enforces unique reference names, bounds versions and inputs, and refuses to overwrite an existing name+version. Verified against the real engine: `manual_recheck` v1 registered, appeared in the catalog, a duplicate returned 409, and an `HTTP` task was rejected with 422.

### Decisions recorded

- Railway is retained only as an existing demonstration; the documented target is one free VM (Oracle Always Free A1: 2 OCPU / 12 GB / 200 GB, verified against Oracle's current Always Free page). Tailscale (free) or Caddy + DuckDNS provide access without buying a domain. Render/Fly no longer offer a usable free always-on tier.
- All new runtime components are open source: Valkey (BSD-3), Caddy (Apache 2.0), PostgreSQL, Conductor OSS. Tailscale and DuckDNS are free services, not open source; Headscale is documented as the self-hosted alternative.

### Still unverified

- No VM has been provisioned, so `compose.prod.yaml`, Caddy TLS and the wizard's remote steps are **untested against a real host**. They are configuration and instructions, not verified deployments.
- Railway still runs the old pinned commit and was not touched.
- Gemini remains disabled and unverified. No paid API call was made.

## Project lifecycle and local coding runner — October 20, 2026

### Implemented

- Added additive project-lifecycle persistence, scoped hashed runner credentials, owner work requests and exact-commit review/publication approval. `project_change` v1 runs on Conductor with a strict runner task domain and zero automatic coding retries; incident workflow versions are preserved.
- Added an outbound macOS OpenCode runner using the official Conductor Python SDK through a narrow authenticated gateway. It uses separate worktrees, isolated agent/test environments, a process lock and SQLite journal. Ambiguous starts and orphaned sessions require reconciliation rather than launching another paid session. Credential/configuration files cannot be automatically committed. Bounded redacted progress, diff, session and test evidence are separate from local raw transcripts.
- Added Work, Changes, Releases and Health views, explicit runner pairing/revocation and approval/rejection, plus expected-release verification against every service's version and readiness evidence. Missing versions, mismatches and failing checks remain unverified. The runner does not deploy or migrate production data.
- GitHub Actions records are retained and classified as CI evidence; deployment history/project deployment timestamps exclude them. CI status refreshes update the same evidence record.
- Project-specific companion work is kept outside this repository; only the generic lifecycle feature ships here.

### Executed verification

- Backend suite re-run by the maintainer during release review: **60 passed, 1 skipped** (the skip is the opt-in `ORCHESTRA_ENGINE_TEST` Conductor contract test), with the existing Starlette/httpx deprecation warning. Includes real correlation-ID start reconciliation, strict-domain task polling, task completion and cancellation, plus authorization, token revocation, approval invalidation/rejection, CI separation and release mismatch/readiness scenarios.
- Official Conductor SDK over the real local HTTP gateway: polling and task completion passed with a deterministic synthetic result; no model was invoked.
- Runner/companion suite re-run during release review: **15 passed, 1 intentionally skipped**, including a real isolated worktree/process/commit and offline-check fixture using a deterministic fake agent, duplicate-delivery prevention, lost-completion acknowledgment, cancellation-before-launch, credential redaction and the SDK URL regression guard.
- Orchestra frontend typecheck passed. Native production build and local Docker production build passed. A failed sandbox build cache had to be moved aside before the native build succeeded; no source workaround was needed.
- Full local Playwright suite: **12 passed**. Includes project creation, runner pairing, unapproved-model rejection, release uncertainty, existing real incident/recovery and real Conductor fail-once/task inspection, plus mobile layout.
- Existing local deterministic engine smoke passed: success, fail-once retry, exhaustion, manual retry, termination and status-filtered search.
- OpenCode 2.1.1 standalone startup/configuration reached the expected nonexistent-provider error using isolated storage, no credentials and an intentionally invalid provider. This validates startup/config parsing, not a real model session.

### Remaining acceptance steps and limits

- No successful live DeepSeek coding session was attempted. A real session still requires explicit provider-use approval and credentials, and is not implied by the deterministic runner fixture.
- No push, PR creation, merge, Cloudflare/Railway change, remote migration, paid provider request or destructive recovery drill was performed. GitHub publication and teammate deployment remain unverified.
- The runner currently supports macOS only and requires trusted local check configuration. Its containment is not a general-purpose hostile-code sandbox.


## Stabilization and general project management — October 20, 2026

### Implemented

- Unified Runs, Automations and Infrastructure under shared navigation. Run/project tabs, filters and selected execution use URL state. Run history and totals share ownership checks; durable execution associations survive project deletion. Verification records are labelled while preserving engine history.
- Added generic repository/environment/service onboarding, editable services and observation history, separate readiness diagnostics, monitoring without a coding runner, and editable work drafts. Disabled, stale, unknown and last-known health are distinct across lists and totals.
- Added project-scoped GitHub connections with public reads, CI/PR evidence and visible failures; read-only Railway account inventory/local linking with explicit unsupported project-token scope; Docker mapping/stopped-container detection; webhook delivery inspection. Deployment records remain distinct from verified releases.
- Added in-app laptop instructions and fresh preflight checks, project-profile companion supervision, bounded coding sessions, readable changes/check evidence and explicit follow-up attempts. Publication is a separate zero-retry Conductor task on the paired runner, requested from the website after exact-evidence approval. Ambiguous starts/publication require reconciliation; duplicate delivery cannot silently repeat a model session or write.
- Completed inspection and validated execution for permitted registered workflow definitions; coding/publication retain dedicated approval flows. Original workflow versions and task restrictions remain intact.
- Fixed proxy PUT/notification routing and empty 204 responses, client filtering that hid server search results, mobile run-name overflow, nested-shell padding and action-message handling. Wide tables scroll within their containers; global overflow clipping was removed.

### Executed verification

- Full backend suite re-run by the maintainer against local PostgreSQL: **60 passed, 1 skipped**, with one existing Starlette/httpx deprecation warning. Includes access/history, freshness, drafts, approval redelivery, preflight reservation, publication correlation recovery/association, a local webhook receiver, local outage/recovery and matched/mismatched/unavailable release evidence.
- Native runner/companion suite re-run during release review: **15 passed, 1 skipped**, including an actual isolated Git worktree and fake-agent process, sandbox checks, duplicate delivery, lost acknowledgment, cancellation/disconnection, preparation failure, publication reconciliation and separate project credentials. These fixtures do not call a model or publish to GitHub.
- Frontend TypeScript check and Docker production build passed. Local Conductor smoke passed for success, fail-once retries, exhausted retries, manual retry, termination and filtered search.
- Full local Playwright suite: **12 passed**. Covers generic onboarding of two projects, editable services/drafts, URL navigation, session expiry, safe automation execution on Conductor, scoped connection setup/error messages, publication task failure without remote writes, truthful run search and actual control bounds at **390, 650, 1024 and 1440 pixels**. These are focused regression flows, not proof of every possible provider/error combination.
- Installed OpenCode help succeeded inside the real macOS sandbox with isolated configuration and no provider credentials; required standalone/JSON/model flags were present. This verifies CLI compatibility, not successful model use.

### Remaining acceptance gates and operational limits

- An acceptance draft for an external companion project is prepared but unapproved. The real DeepSeek → checks → review → draft-PR acceptance cycle still requires laptop provider/GitHub setup, explicit model-use approval with a usage limit, then separate exact-commit publication approval. No paid call, push, PR publication, deployment, provider-resource mutation or remote database operation was performed.
- Live Railway credential discovery, provider permission/rate limits, real GitHub publication and teammate deployment are not established by mocked/local regression tests. The runner remains macOS-only; configured local check commands must be trusted. A runtime limit is not a monetary billing cap.
- Engine history scans paginated engine results to apply consistent ownership/filtering before counts; scale evaluation and indexing remain future work. No new scheduler or execution database replaced Conductor.

### Release review — October 21, 2026

- The maintainer reviewed and re-ran this work before publication: a duplicate migration file (`0010_publication_associations 2.sql`) made fresh environments retry an applied migration, and two tests still assumed the removed companion importer. Both are fixed; the suite above is the post-fix result.
- Maintainer-specific companion work was removed from the public repository for this release: the importer route, its UI action, the companion patch, screenshots and project references now live outside the tracked tree. The generic lifecycle feature and its tests remain.
- Not verified by the maintainer: a live model session, GitHub publication, or any hosted deployment. The runner suite uses deterministic fixtures and makes no provider calls.

## Console readability fixes and migration guard — October 21, 2026

- Reworked the Overview "Project groups" and Settings "Clusters" rows into name-plus-detail rows with a kind tag on the right; the previous timestamp grid stretched pills into tall ovals and pushed labels to the panel edge.
- Replaced the plain-text project readiness list with status cards (green "configured" / amber "setup needed", explanation and a setup link) and kept the Work/Changes/Releases/Health tabs as a proper tab row.
- Fixed the add-project environment step: the three checkboxes were inheriting the column-oriented form-label styles (checkbox above the text) and now render as aligned inline choices.
- Stopped timeline status pills from stretching, made long audit details truncate instead of clipping the table, and removed the cramped KPI numeral spacing.
- Added a migration-name guard (`^\d{4}_[a-z0-9_]+\.sql$`) plus ignore rules for cloud-sync conflict copies. A `0002_… 2.sql` duplicate had made the API restart-loop on `PermissionError`; the loader now refuses such files and a unit test covers it.
- Verified after the changes: **61 backend tests passed, 1 skipped**; typecheck clean; production build compiled; **12 Playwright tests passed**; deterministic engine smoke passed.

## Railway production upgrade — October 31, 2026

- The trial expired and the account moved to Railway Hobby. All five services (`conductor`, `api`, `workers`, `web`, `postgres`) report `RUNNING`, but every application deployment was still pinned to `1c0ce19`, so the paid plan restored the old build rather than the control-plane release.
- Deployed the current working tree to `api`, `web` and `workers` with `railway up` (source upload): auto-deploy is off and the services are pinned, so a commit repoint was not available through the CLI. Consequence: the running build includes uncommitted local work and is no longer commit-pinned; a plain redeploy will not reproduce it byte for byte.
- API variables added (values deliberately not recorded here): `DATABASE_HOST`, `DATABASE_PORT`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_NAME=orchestra`, `DATABASE_ADMIN_NAME`, `OWNER_PASSWORD`, `SECRET_KEY`, `HTTP_CHECK_ALLOW_PRIVATE=false`, `ENABLE_GEMINI=false`. `CONTROL_PLANE_TOKEN` unchanged so workers keep polling. Generated secrets are in `.env.railway-prod` (mode 600, gitignored).
- API startup log: `created application database orchestra`; migrations `0001`–`0010` applied; Conductor metadata `POST`/`PUT` returned 200; `monitoring collector started (tick=2.0s)`.
- Verified live: public HTTPS 200; unauthenticated `/api/projects`, `/api/dashboard`, `/api/incidents`, `/api/workflows` and `/api/infrastructure` all return 401 (they returned 404 on the old build, which allowlisted only three resources); owner-password login returned 200 and issued the session cookie; `/api/infrastructure` reports storage `connected`, engine `connected`, api `up`, four workers `polling`, telemetry `available`, gemini `disabled`; a real `diagnostic_pipeline` with `failure_mode=once` reached `COMPLETED` — `cp_diagnose_incident` FAILED on attempt 0 and COMPLETED on attempt 1 — and the worker log shows the intentional failure.
- Pre-deploy: **76 backend tests passed, 1 skipped** inside the api image; frontend typecheck and production build clean. `test_database_config` fails only if `DATABASE_ADMIN_NAME=conductor` is exported into the test process (the test builds a default `Settings`); it passes natively.
- After the MCP work the same image runs **93 passed, 1 skipped** (16 of those are the new MCP tests).
- Not verified: the Playwright browser suite against Railway (not run), Railway per-service health beyond deployment state, connector provider calls, and anything behind Gemini (disabled).

## Read-only MCP server — October 31, 2026

- Added `backend/app/mcp_server.py`: a stdio MCP server that wraps the authenticated REST API, with six read tools and two write tools gated behind `MCP_ENABLE_WRITES`. `mcp==2.3.0` added to `requirements.in`; the resolved file adds 13 packages and changes no existing pin.
- Safety: the token is only sent as a Bearer header and never echoed in a result; read-only by default; write tools hard-code `diagnostic_pipeline`, so no paid model call is reachable; execution and incident payloads are wrapped in an `untrusted` envelope; every response uses an explicit field whitelist; text is clipped to 2000 characters and logs to 20000.
- Verified: **16 unit tests pass** (`tests/test_mcp_server.py`, mocked transport, no engine or database), and a live stdio smoke against the local Compose stack connected, listed eight tools, returned real storage/engine state, refused `start_diagnostic` while writes were off with a readable reason, then with `MCP_ENABLE_WRITES=true` started a real `diagnostic_pipeline` that reached `COMPLETED`.
- Not verified: MCP against the hosted Railway API (it has no public domain, so a laptop cannot reach it; see `docs/MCP.md`), and no MCP client other than the Python SDK was exercised.

## CI dependency fix — October 31, 2026

- The `verify` job had failed on every push since the script checks were added: `python scripts/smoke.py` ran on the runner's bare Python, which has no `httpx` or `python-dotenv`, so the step died with `ModuleNotFoundError` before any engine check ran. The job never reached Playwright or the recovery drill.
- The job now installs `backend/requirements.txt` (cached on that file) before running the scripts. Run `8bd0bcd` is the first recorded **success**: typecheck, production build, Compose stack, backend suite, script suite, engine smoke, Playwright and the restart-recovery drill all passed.
- The failure was pre-existing and unrelated to the Railway or MCP work; earlier runs failed at the same step.

## Scoped tokens and an agent-operable MCP server — October 31, 2026

- Added scoped machine tokens (`api_tokens`, migration `0011`): `read`, `operate` and `admin`, stored as SHA-256 fingerprints, minted once via `POST /api/tokens` and revocable. The required scope is inferred from the verb and path (`required_scope`), so deletes, `/publish`, `/verify`, `/publication*`, connectors, settings and token management are admin-only without editing 60 route decorators.
- Audit records now attribute a request to the credential that made it (`token:<label>`), while explicit actors such as `system` are unchanged. This is what makes an agent's actions reviewable.
- Extended the MCP server from 8 to 19 tools (clusters, projects, services, checks, executions, incidents, audit) and added a Streamable HTTP transport (`--http`) with its own `MCP_CLIENT_TOKEN`, separate from the `CONTROL_PLANE_TOKEN` that bounds what the server may do. The `MCP_ENABLE_WRITES` flag is gone: token scope now decides, and the API enforces it.
- Deliberately still absent: deletes as tools, workflow-definition registration, connector credentials, and anything that reaches `incident_analysis`. The paid model call is not reachable from MCP.
- Verified: **118 backend tests passed, 1 skipped** (including 21 MCP and 16 scope tests). Live over HTTP MCP with an `operate` token: 19 tools listed, `create_cluster` created a real cluster, `list_clusters` read it back, and the audit trail recorded `token:claude-code cluster.create`. OpenCode reconnected on the new tool surface; Claude Code reports the endpoint connected.
- Not verified: a model-driven Claude Code run (the CLI is installed but not logged in on this machine), Codex (not installed), and the hosted MCP endpoint (not deployed; the Railway API still has no public domain).

### Hosted MCP endpoint — October 31, 2026

- Added a sixth Railway service `mcp` (built from `Dockerfile.mcp`, root `/`) publishing only the MCP tool surface at `https://mcp-production-89f3.up.railway.app/mcp`. The API itself stays private: the service reaches it at `http://api.railway.internal:8000`.
- It holds an `operate`-scoped token (label `mcp-hosted`), so deletes, publishing, credentials and token management are unreachable, and the API enforces that rather than the MCP layer. Clients authenticate with a separate `MCP_CLIENT_TOKEN`.
- `POST /api/tokens` is now reachable through the dashboard proxy so a scoped token can be minted without shell access to the private network. It remains admin-only: an owner session or the master token is required, and the call is audited.
- The SDK's DNS-rebinding protection rejected the Railway hostname with `421 Invalid Host header`; the server now takes `MCP_ALLOWED_HOSTS` and passes it to `TransportSecuritySettings`.
- Verified against production over HTTPS: 19 tools listed, `infrastructure_health` returned storage/engine connected with four workers polling, `create_cluster` created a real cluster, `list_clusters` read it back, and the audit trail recorded `token:mcp-hosted cluster.create`.
- Not verified: a model-driven Claude Code or Codex session against the hosted URL (Claude Code is installed but not logged in here; Codex is not installed).

### Codex verification — October 31, 2026

- Installed `@openai/codex` (0.166.0, already logged in via ChatGPT) and committed a project-scoped `.codex/config.toml` pointing at the hosted MCP endpoint with `bearer_token_env_var = "ORCHESTRA_MCP_TOKEN"`. `codex mcp list` reports `orchestra ... enabled | Bearer token`.
- Ran a real Codex session against production: it called `create_cluster` and `list_clusters` over MCP. Independently confirmed in the API: cluster `Codex Demo` exists and the audit trail records `token:mcp-hosted cluster.create {'name': 'Codex Demo'}`. This closes the gap left by the Claude Code check, which could not run without a login.
- Found and recorded an operational detail: `codex exec` uses approval policy `never`, so MCP calls are refused unless run with `--dangerously-bypass-approvals-and-sandbox`; the interactive client prompts per write instead. The committed config uses `default_tools_approval_mode = "writes"` so read tools stay unattended.
- Not verified: the ChatGPT desktop app configuration and the OpenAI Responses API remote-MCP path (no API key used).

## Local Compose as the default deployment — November 4, 2026

- Made the local Docker Compose stack the documented default deployment. The Railway project itself was not touched, changed or deleted by this work; `docs/RAILWAY.md` now records only that the hosted deployment was retired and points at this history.
- Added an `mcp` service to `compose.yaml`, built from `Dockerfile.mcp`, published only on `127.0.0.1:8765:8765`, with `CONTROL_PLANE_URL=http://api:8000`, `PORT=8765`, `depends_on` the healthy API, `restart: unless-stopped` and a `/healthz` healthcheck. The SDK compares `Host` values exactly including the port, so `MCP_ALLOWED_HOSTS` lists `localhost`, `127.0.0.1`, `localhost:8765` and `127.0.0.1:8765`.
- Used Compose profile `mcp` rather than enabling the service in `make up`: `.env.mcp-local` is gitignored, so a fresh clone and CI would otherwise fail before the stack starts. `env_file` is marked `required: false`; the service is started with `docker compose --profile mcp up -d --build --wait mcp`.
- The service maps `.env.mcp-local`'s `MCP_CONTROL_PLANE_TOKEN` (operate-scoped) to `CONTROL_PLANE_TOKEN` and refuses to start without it. It never uses the master token from `.env`.
- Added an unauthenticated `GET /healthz` route to `backend/app/mcp_server.py` for the container healthcheck. The bearer guard still rejects `/mcp` without a token.
- Pointed `.mcp.json`, `.codex/config.toml` and `docs/MCP.md` at the local endpoint (`opencode.json` was unchanged: it already uses the local stdio launcher); removed hosted Railway endpoint instructions and hostnames. `docs/FREE_DEMO.md` now records that Quick Tunnels are no longer used, and `docs/DEPLOY_FREE.md` states that local Compose is the default, the VM is optional, and the VM profile has never been verified on a real host. README and architecture references were corrected; Railway connector text is unchanged.

### Executed verification

- `docker compose config --quiet` → exit 0. Default services are `postgres`, `redis`, `conductor`, `api`, `web`, `workers`; adding `--profile mcp` lists `mcp`.
- `docker compose build mcp` → image `orchestra-ai-mcp:latest` built successfully.
- `docker compose run --rm --no-deps -v "$PWD/backend:/app" api python -m pytest tests/test_mcp_server.py -q` → **23 passed**.
- `docker compose run --rm --no-deps -v "$PWD/backend:/app" api python -m pytest tests -q` → **119 passed, 1 skipped** in 11.51 s (the skip is the existing opt-in engine contract test).
- The built image was run on a temporary alternate loopback port (`18765`), not on 8765: `GET /healthz` → 200, unauthenticated `POST /mcp` → 401, authenticated empty POST → 400 (host accepted, body invalid). The temporary container was removed.
- `git grep -n 'up.railway.app'` now matches only the three historical entries in this file (lines about the October trial and the hosted MCP service).

### Not verified — do not treat as complete

- `docker compose up -d --build --wait mcp` and the required `GET http://127.0.0.1:8765/healthz` → 200 check could not run: PID 35601, an older `python -m app.mcp_server --http` process started four days earlier, already listens on port 8765 (bound to all interfaces, `*:8765`). It was deliberately not killed. That old process returns 404 for `/healthz` and 401 for unauthenticated `POST /mcp`, so those responses do **not** validate the new service.
- `.env.mcp-local` currently defines only `MCP_CLIENT_TOKEN`. It lacks the required `MCP_CONTROL_PLANE_TOKEN`, so the Compose service would refuse to start even after 8765 is free. The file was not edited. MCP clients were not re-pointed or exercised against a running local service.
- `scripts/mcp_smoke.py` was read and not run: it targets a stdio server and still expects the removed `MCP_ENABLE_WRITES` gate, so it needs updating before it can validate the current scoped-token HTTP surface.
- Railway was not contacted, deleted, redeployed or otherwise modified. The optional VM profile remains unverified on a real host, and no frontend build or browser suite was run because this change touched no frontend source.

### Local MCP service brought up — November 5, 2026

- The owner cancelled the Railway Hobby subscription in the dashboard. `railway status` now reports all five services and PostgreSQL **Offline**; the former dashboard and MCP URLs return 404. The project and its volume still exist and have not been deleted.
- Stopped the stale PID 35601 listener. It had been started from an OpenCode shell on October 31, held a non-master token and listened on all interfaces behind the client token. Its graceful shutdown waited on an open client connection, so it was killed after two `SIGTERM`s.
- Minted an `operate`-scoped token (label `mcp-local`) through `POST /api/tokens` and appended it as `MCP_CONTROL_PLANE_TOKEN` to `.env.mcp-local` (mode 600, gitignored). The value was never printed. The existing `MCP_CLIENT_TOKEN` was kept, so existing local client configuration still authenticates.
- `docker compose --profile mcp up -d --build --wait mcp` → `orchestra-ai-mcp-1` **healthy**, published only on `127.0.0.1:8765`.
- Verified: `GET /healthz` → 200; unauthenticated `POST /mcp` → 401; the server process (PID 1) holds the scoped token, which differs from the master token; with that token `GET /api/projects` → 200 and the admin-only `DELETE /api/tokens/{id}` → 403.
- A real MCP client (Claude Code, user-scoped `orchestra-local` → `http://127.0.0.1:8765/mcp`) reconnected to the container: `infrastructure_health` returned storage/engine connected, API up, four workers polling, Gemini disabled; `list_projects` returned five projects.
- Not verified: the project-scoped `.mcp.json` entry, which needs `ORCHESTRA_MCP_TOKEN` exported to the client and was rejected with 401 here; Codex and OpenCode against the container; behaviour across a Mac reboot. `scripts/mcp_smoke.py` remains stale.

### Agent session review, first slice — November 13, 2026

Direction changed: Orchestra AI now leads with reviewing coding-agent sessions (`docs/plans/agent-session-review.md`). The triage-agent and Nitro ideas were dropped before any work started. The control plane is unchanged.

- Added `review/`, a standalone package (`orchestra_review`) that uses only the standard library and needs Python 3.11 or later. It reads Claude Code transcripts (`~/.claude/projects`, one session per file, with subagent files kept separate) and OpenCode sessions (through `opencode session export`, or from saved export files).
- Detectors:
  - recurring mistakes across sessions, matched on the last error line with numbers, ids and runs of `=` ignored;
  - blind retries (identical failure with nothing in between that could have changed the result);
  - unchanged repeats (identical output 3 or more times within 15 steps);
  - failure streaks.
- Claude Code permission denials, auto-mode classifier refusals and user interruptions count as blocked, not failed. Claude Code usage is counted once per `message.id`, because streaming repeats it for each content block.
- Cost appears only where the agent recorded it, and the report says that Claude Code's figure is its own list-price number. Evidence is redacted for credential-shaped strings.
- OpenCode exports are written to a temporary file: through a pipe, a 260 KB export arrived truncated and failed to parse.
- Added a CI step that runs `review/tests` in the API container.

### Executed verification

- `docker compose run --rm --no-deps -v "$PWD/review:/review:ro" api python -m pytest /review/tests -q -p no:cacheprovider` → **11 passed** (Python 3.11). The fixtures are synthetic; no real transcript is used in tests.
- `pip install ./review` into a fresh virtual environment → the `orchestra-review` command ran from `/tmp`.
- Real run on this Mac (`python -m orchestra_review --opencode-project ..`): 24 sessions (20 Claude Code, 4 OpenCode), 3,586 tool calls, 69 failed, 7 blocked.
  - **0 wasted steps** under the in-session rules.
  - **33 of 69 failures (48%) recur across sessions.** The largest groups: `pdftoppm` missing (8 sessions), zsh `=` expansion from `echo ====` (5 sessions, 7 failures), `No module named 'fitz'` (5), and zsh "no matches found" on an empty glob (5).
  - This result is why the problem statement now leads with recurring mistakes rather than in-session waste.

### Not verified

- The new CI step has not run in GitHub Actions yet.
- Only this Mac's sessions have been read; other people's transcripts may use fields this importer has not seen.
- OpenCode is read for one project directory at a time.
- The "last error line" rule can group two unrelated failures that share a generic last line, and it can split one cause that prints different last lines. It has not been checked against hand labels.
- No model is used yet; suggested instruction lines are the next slice.

### Agent session review, second slice: fixes and measurement — November 13, 2026

- `orchestra_review/fixes.py` suggests one instruction line per recurring mistake.
  - **Rules** cover a missing program (with a Read-tool-specific line for PDFs), a Python module that can't be imported, zsh `=` expansion, and zsh globs that match nothing.
  - **Optional drafting:** a local Ollama model (`--model`, `--model-url`) drafts a line when no rule matches. The evidence is redacted and wrapped as data.
  - **What a draft must pass:** it is kept only if it is 20–220 characters, names a distinctive word from the cause, and contains no URL, download, delete, `sudo`, `eval` or base64 pattern.
- `orchestra-review apply <id> --to FILE` appends lines with a dated `<!-- orchestra-review:<id> <date> -->` marker.
  - It never writes the same id twice.
  - It refuses model-drafted lines unless `--include-drafted` is passed.
- `orchestra_review/instructions.py` finds markers in the global Claude Code and OpenCode instruction files, in each session project's `AGENTS.md` and `CLAUDE.md`, and in any `--instructions` file. For each marker, it reports how many governed sessions hit the mistake before and after the date. With fewer than 5 sessions afterwards, the verdict is "too early".
- The signature now keeps runs of `=` as `==` instead of masking them, so zsh `=` expansion stays recognisable.
- The README now opens with this tool and its real results; the control plane follows as "The control plane underneath".

### Executed verification

- `docker compose run --rm --no-deps -v "$PWD/review:/review:ro" api python -m pytest /review/tests -q -p no:cacheprovider` → **19 passed** (Python 3.11). The model path was exercised against a local HTTP stub: it accepted a grounded draft and rejected an injected `wget` line. A secret placed in the evidence did not reach the prompt. An unreachable model yields no line rather than an error.
- Real run (24 sessions, 3,689 tool calls, 70 failed): 33 failures recur across sessions. Rules produced a line for 6 of the 7 recurring causes. The exception is the browser pane refusing local-file tabs, which needs `--model`.

### Not verified

- No line has been applied to a real instruction file, so no real before-and-after result exists yet.
- The model drafter has not run against a real model. Ollama is not installed on the Mac, and the Nitro's Ollama did not answer on `varuntx-nitro-an515-54:11434` over Tailscale; it probably listens only on localhost.
- The new CI step from the first slice has not run in GitHub Actions; the slice is unpushed.

### First fixes applied to a real instruction file — November 13, 2026

- With the owner's approval, ran `orchestra-review apply` for the six rule-based fixes (`6eab0c6e`, `14b08e4d`, `97e10ce7`, `ac5eae34`, `a48e1ed9`, `06cd6b75`) into `~/.claude/CLAUDE.md`. The file did not exist before.
- **Found while applying:** a date-only marker would have counted sessions that started earlier the same day, without the line, as "after". Markers now carry a UTC time (`2026-11-13T17:58Z`) and the comparison uses it. The first file, written seconds earlier with date-only markers, was checked to contain only those six lines, removed, and rewritten. 19 tests pass, including a same-day case.
- **Baseline from the real report:** of 20 Claude Code sessions before the marker, these mistakes appeared in 8 (`pdftoppm`), 5 (zsh `=`), 5 (`fitz`), 5 (zsh empty glob), 2 (`pypdf`) and 2 (`docx`). After: 0 of 0, reported as "too early".
- **Not verified:**
  - No session has run since the marker, so whether the lines change agent behaviour is unknown.
  - OpenCode sessions do not read this file.
  - A future "0 after" will not distinguish a working fix from sessions that never tried the same action. Exposure-based counting is the noted next refinement.

### Fixes judged only on sessions that tried the action — November 13, 2026

- Each fix rule now has an exposure test: which steps attempted the action, whether or not they failed. The fallback for causes no rule covers is a step of the same kind that mentions a distinctive word from the cause.
- The before-and-after comparison counts sessions that tried the action, and judges the verdict only on those. "Too early" holds until 5 such sessions follow the marker. Sessions that hit the mistake always count as attempts. If a marker's mistake is absent from the logs being read, the row falls back to all sessions and says so.
- **Baseline, re-measured on the real logs (hit / tried, Claude Code, before 2026-11-13T17:58Z):**

  | Mistake | Hit / tried |
  | --- | --- |
  | `pdftoppm` | 8/9 |
  | zsh `=` | 5/14 |
  | `fitz` | 5/9 |
  | zsh empty glob | 5/15 |
  | `pypdf` | 2/9 |
  | `docx` | 2/3 |

  After: 0/0, reported as "too early".
- `docker compose run --rm --no-deps -v "$PWD/review:/review:ro" api python -m pytest /review/tests -q -p no:cacheprovider` → **21 passed**. The tests include a case where 8 later sessions exist but only 2 tried the action, which stays "too early".
- **Not verified:** the exposure tests are pattern approximations and have not been checked against hand labels. For example, zsh's `[[ a == b ]]` is safe but counts as an attempt.

### Shareable summaries, repo page, first push — November 13, 2026

- Pushed `052d808` (fix suggestions, apply and measurement) to `main`. With the owner's approval, changed the GitHub repository description to "Finds the mistakes your coding agent repeats across sessions, from local logs" and cleared the homepage, which pointed to the retired Railway app.
- Added `orchestra-review share` and `orchestra-review combine` (`orchestra_review/share.py`).
  - **A share contains:** counts, agent names, model names, months, and per-cause rows (rule category, tool kind, scrubbed cause, sessions hit and tried, failed steps).
  - **A share never contains:** session ids, titles, projects, commands or costs. Causes are scrubbed of paths, file names, URLs, emails and credential-shaped strings.
  - `share` prints a preview of everything in it on stderr. `combine` counts each person once per cause.
- Fix rules now carry a category name.
- Rule-less causes now count an attempt as a call to the same tool that failed, instead of any step that mentions a word from the cause. On the real logs, the browser local-file cause went from 4/23 to 4/6 sessions.

### Executed verification

- `docker compose run --rm --no-deps -v "$PWD/review:/review:ro" api python -m pytest /review/tests -q -p no:cacheprovider` → **25 passed**. These include a synthetic share built from sessions full of names and paths, asserting none survive, and an end-to-end CLI share.
- A real share from this Mac (25 sessions, 3,785 tool calls, 72 failed, 33 recurring) was searched for the owner's name, home paths, project names and temp paths: none found.

### Not verified

- No other person's share has been collected yet.
- The scrubbing is pattern-based. A cause quoting a bare word (for example a private project name with no path or extension) would pass through, which is why the preview is shown before sending.
- GitHub Actions "Verify control plane" passed for `052d808` and `c383e90` (run 43481247331). That includes the new `review/tests` step, its first run in CI.

### Orchestra Review moved to its own repository — November 15, 2026

- With the owner's approval, created the public repository [VarunTx/orchestra-review](https://github.com/VarunTx/orchestra-review). It was built with `git subtree split --prefix=review` from this repository. Its 3 commits carry over with their messages, minus the `Co-Authored-By: Claude` lines, which the owner's global instructions now forbid. This repository's pushed history was not rewritten.
- The new repository adds an MIT licence, PyPI metadata, a pytest dev extra, CI (Python 3.11–3.13 on Linux, 3.13 on macOS) and `docs/design.md`. Locally, 25 tests pass under Python 3.15 in a fresh virtual environment.
- Removed `review/` and its CI step from this repository. The README leads with the control plane again and points to the new repository, and `docs/plans/agent-session-review.md` is now a pointer. The entries above remain the record of the first slices.

### Kubernetes deployment, verified in CI — November 30, 2026

- Added Kustomize manifests (`deploy/k8s/`) for the full stack:
  - PostgreSQL as a StatefulSet with a persistent volume claim;
  - Valkey, Conductor (same pinned digest as Compose), the API, the workers and the web dashboard as Deployments, with readiness and liveness probes and resource requests and limits;
  - the API waits for Conductor with an init container;
  - the API, workers and web run as non-root.
- `deploy/k8s/kind-up.sh` goes from a clean clone to a running kind cluster: it generates `.env` if missing, builds and loads the two images, creates the Secret from `.env` and the Conductor ConfigMap from `infra/conductor.properties`, applies the manifests and waits for every rollout.
- `scripts/k8s_recovery.py` repeats the Compose crash checks with pods: workers scaled to zero, a worker pod force-deleted mid-task, and a Conductor pod deleted.
- Added a `kubernetes` job to GitHub Actions that runs all of this on a kind cluster.
- **Found on the first CI run:** Kubernetes injects variables for each Service. The Service named `postgres` set `POSTGRES_PORT=tcp://<ip>:5432`, which `infra/conductor.properties` read as its port, so Conductor built an invalid JDBC URL. Every pod now sets `enableServiceLinks: false`.

### Executed verification

- GitHub Actions run 46479280580 on branch `kubernetes-deploy`: the `verify` job (Compose) and the new `kubernetes` job both passed.
- `kind-up.sh` took 118 s, building the images and bringing up all six services. The smoke and recovery tests took 176 s.
- **Smoke:** success with 1 analysis attempt; fail-once recovery with 2; exhaustion with 3; manual retry; terminate; status filtering.
- **Recovery on Kubernetes:**
  - queued durably with no worker pod, completed after workers returned;
  - a worker pod killed mid-task was retried by Conductor (retryCount > 0) and the workflow completed;
  - completed history survived a Conductor pod restart.

### Not verified

- No managed cluster: GKE or other cloud Kubernetes has not been used.
- No ingress or TLS: the dashboard is reached through `kubectl port-forward`.
- Single replicas only; no HorizontalPodAutoscaler or PodDisruptionBudget.
- The MCP service from the Compose `mcp` profile is not part of the Kubernetes manifests.
