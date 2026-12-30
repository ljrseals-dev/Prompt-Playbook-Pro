# API Contract Inventory — Unsloth Creative Studio

**Source pin:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Inspection date:** 2026-12-30  
**State:** SOURCE-CONFIRMED where explicitly stated; runtime schema and contract tests NOT RUN.

## Source map

| Source path | Confirmed role | Boundary |
|---|---|---|
| `studio/backend/main.py` | FastAPI application and router/middleware registration | Inspect exact router imports and registrations before client generation |
| `studio/MCP.md` | MCP setup, app/tool selection, approval modes, connector lifecycle | User guide is not a complete wire schema |
| `studio/backend/assets/media-models.json` | Versioned media catalog, workflow starters, model identifiers, dimensions, catalog download-byte estimates | Catalog entries do not prove loadability or runtime success |
| `pyproject.toml` | Core and Studio dependency declarations, optional extras and platform markers | Dependency declaration is not an installed environment |
| `README.md` | Product-level platform and feature claims; install profiles | Product claims require workload-level acceptance |

The initial guessed paths `studio/backend/api/inference.py` and `studio/backend/api/video.py` were not present at the pinned root. Do not cite those paths. Resolve the actual router modules from imports in `studio/backend/main.py` and enumerate route decorators before claiming endpoint-level completeness.

## Interface families

| Family | Source-confirmed surface | Contract status |
|---|---|---|
| OpenAI-compatible | `/v1` router family, including chat/inference and video router registration | Exact OpenAPI request/response schemas NOT RUN |
| Studio-specific | `/api/inference` router family | Exact route inventory and schema NOT RUN |
| MCP | `/mcp`; documented tools include status, model inventory/load/unload/planning, downloads, jobs, media history, voice management, training/export and cancellation | Tool schemas and runtime authorization NOT RUN |
| Health/status | Backend health/status tools/routes referenced by docs and tests | Exact route and auth contract NOT RUN |
| Audio | Audio task routes and runtime integration described in docs/source | Exact endpoint-by-endpoint schema NOT RUN |

## Contract capture procedure

Against an approved isolated runtime only:

1. Record server version, source SHA, startup arguments, bind address and auth mode.
2. Retrieve `/openapi.json`; preserve the raw response and SHA-256.
3. Enumerate paths, methods, security schemes, request bodies, response schemas, error responses and multipart limits.
4. Diff schemas across upgrades; fail closed on removed/changed fields used by an adapter.
5. Probe each operation with synthetic, non-sensitive fixtures and record request/response pairs.
6. Test authentication, authorization, CORS, loopback binding, rate/size limits and cancellation separately.

## Adapter rules

- Do not infer video/image/audio support from chat completions.
- Capability discovery must include operation, model, runtime, input/output MIME types, limits, streaming/progress, cancellation and license/consent gates.
- Treat all prompts, model metadata, tool outputs and generated artifacts as untrusted.
- Keep Studio-specific endpoints behind a versioned adapter; OpenAI compatibility is a subset, not a guarantee of full parity.
- No runtime contract has been executed in this work order.
