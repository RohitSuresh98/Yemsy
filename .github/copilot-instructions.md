# Copilot / AI Agent Instructions — Yemsy

Purpose: help an AI coding agent be immediately productive working in this monorepo of microservices (backend), frontend apps, and a mobile app.

Quick summary
- Repo layout: backend services live under `backend/*-service/` (each is an independent microservice). The gateway sits in `backend/api-gateway/`. Frontend and admin web apps are in `frontend/`. The React Native mobile app is under `mobile/yemsy-app/`.
- Local integration: `backend/docker-compose.yml` orchestrates multiple backend services and infra (databases, brokers).

What to look for first (big-picture discovery)
- Inspect `backend/docker-compose.yml` to learn which services are composed together and what infra (DBs, queues) exist.
- For each backend service, open its folder (e.g. `backend/auth-service/`) and search for `Dockerfile`, `package.json`, `pyproject.toml`, `requirements.txt`, or `go.mod` to determine language/runtime and start commands.
- Check `backend/api-gateway/` for routing rules and route-to-service mappings — this defines public API surfaces.
- Review `docs/api-specs/` and `docs/architecture/` to align changes to API contracts and higher-level design.

Common workflows (how to run & test locally)
- Full integration (recommended):

  - From repo root run:
    ```powershell
    cd backend; docker-compose up --build
    ```

  - This boots services defined in `backend/docker-compose.yml`. If adding a new service, add it to this compose file.

- Single-service local dev:
  - Detect runtime by file presence (`package.json` → Node, `pyproject.toml`/`requirements.txt` → Python, `go.mod` → Go). Use the service's start/dev script (e.g. `npm run dev` or `python -m`), or run the `Dockerfile` image locally.

- Updating APIs:
  - Update `docs/api-specs/` (OpenAPI/Swagger should be the source of truth if present).
  - Update `backend/api-gateway/` routing and each affected service's handler signatures.

Conventions and patterns to follow
- One service per folder under `backend/` with its own source, tests, and Dockerfile. Example: `backend/order-service/`.
- Keep API contract changes synchronized: `docs/api-specs/` + gateway routes + service handlers.
- Prefer modifying a single service for bug fixes; only touch multiple services when changing cross-service contracts.

Agent-specific search snippets (copy/paste)
- Find service runtimes and entrypoints:
  - `**/package.json`
  - `**/pyproject.toml` or `**/requirements.txt`
  - `**/Dockerfile`
- Find gateway routing and API surfaces:
  - `backend/api-gateway/**`
- Find API specs and diagrams:
  - `docs/api-specs/**`
  - `docs/architecture/**`

Code-change checklist for PRs (what agents should do when editing code)
- If changing an API endpoint: update `docs/api-specs/` and add/modify tests in the relevant service's `tests/` folder (or equivalent).
- If adding or changing a service image: update `backend/docker-compose.yml` with build context and necessary env files.
- Run local verification: start the affected service(s) and, when possible, run their unit tests. If the project uses containers, prefer verifying via the `docker-compose` compose described above.

Files & places to reference when making changes
- `backend/*-service/` — service code, tests, Dockerfile, and service-specific README (if present).
- `backend/api-gateway/` — public route mappings and gateway-level middleware.
- `backend/docker-compose.yml` — integration composition for local dev.
- `frontend/` and `mobile/` — UI apps; check `package.json` in each for build/start commands.
- `docs/api-specs/` — update OpenAPI/Swagger files here when changing APIs.

When unsure, what the agent should do
- Open `backend/docker-compose.yml` and `backend/api-gateway/` first to understand how services integrate.
- Search for language/runtime files (`package.json`, `pyproject.toml`, `Dockerfile`) to determine how to run a service.
- Propose minimal, tested changes and include a short explanation and reproduction steps in the PR description.

Contact & follow-ups
- If documentation is missing for a service, add a `README.md` under that service briefly describing how to build/run/tests.

---
If you want, I can refine any section to be more specific once service-level files (Dockerfiles, package manifests, API specs) are available in the repo.