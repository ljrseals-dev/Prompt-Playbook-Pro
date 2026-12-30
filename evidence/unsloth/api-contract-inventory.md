# API Contract Inventory — Unsloth Creative Studio

**Source pin:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Source state:** SOURCE-CONFIRMED from pinned source. No backend was launched; OpenAPI and runtime contracts are NOT RUN.

## Router registration and source map

The FastAPI application is assembled in `studio/backend/main.py`. The pinned source registers these relevant routers:

| Source module | Registered prefix | Purpose / boundary |
|---|---|---|
| `studio/backend/routes/inference.py` | `/api/inference` and `/v1` | Studio inference plus OpenAI-compatible inference surface; same router is mounted twice |
| `studio/backend/routes/video.py` | `/api/inference` | Studio video load/generate/progress/queue/cancel/gallery routes |
| `studio/backend/routes/video.py` OpenAI video router | `/api/inference` and `/v1` | OpenAI-compatible video route family; separate router object |
| `studio/backend/routes/audio_tools.py` | `/api/inference` | Audio gallery processing, formats, model options and pronunciations |
| `studio/backend/routes/models.py` | `/api/models` | Model inventory and lifecycle-related model management |
| `studio/backend/routes/mcp_servers.py` | `/api/mcp/servers` | MCP connector configuration/management APIs; not the MCP protocol endpoint |
| `studio/backend/routes/whisper.py` | `/api/whisper` | Whisper update-status route |
| `studio/backend/main.py` | `/api/health` | Backend health endpoint |

The app sets OpenAPI at `/openapi.json`. Exact request/response models, auth requirements and error schemas must be read from the generated schema for the running pinned build; source decorators alone do not establish a complete wire contract.

## Source-confirmed route examples

The following paths are relative to their router prefixes:

- `routes/inference.py`: `POST /load`, `POST /validate`, `POST /estimate-memory`, `POST /unload`, `GET /status`, `GET /load-progress`, `POST /generate/stream`.
- The same inference router is mounted at both `/api/inference` and `/v1`. OpenAI-compatible route decorators in that module include `POST /chat/completions`, `POST /completions`, `POST /embeddings`, `POST /responses`, `POST /audio/speech`, `POST /audio/transcriptions`, `POST /audio/translations`, and `POST /audio/analyze`. Do not assume every Studio-specific path is semantically supported under both prefixes; verify the generated OpenAPI and route guards.
- `routes/video.py`: `POST /video/download-plan`, `POST /video/load`, `GET /video/load-progress`, `POST /video/generate`, `GET /video/generate-progress`, `GET /video/queue`, `POST /video/generate/cancel`, `GET /video/status`, `POST /video/unload`, and video gallery routes.
- `routes/audio_tools.py`: `GET /audio/formats`, `GET /audio/model-options`, audio gallery download/process/join routes, and pronunciation settings routes.

These are source-level route registrations, not successful HTTP probes. Some decorators are multiline or conditionally registered; this list is representative, not a complete OpenAPI dump.

## MCP protocol surface and authorization

Source files:

- `studio/backend/mcp_server.py`
- `studio/backend/studio_mcp/tool_access.py`
- `studio/backend/studio_mcp/profile.py`
- `studio/backend/studio_mcp/gate.py`
- `studio/backend/studio_mcp/tools/{status,models,text,images,audio,video,jobs,data,training,export,library,apps,cancel}.py`
- `studio/MCP.md`

The MCP server is mounted at `/mcp` but its source docstring says it is off until the owner enables it. The gate requires a valid full-access Unsloth Studio API key; workflow and inference-only keys are rejected. When disabled, ordinary callers receive a 404-like response; a valid full-access key may receive an explanatory disabled hint. Foreign browser origins are refused. Tool-level owner switches remove disabled tools from discovery and reject calls to disabled tools.

The server builds its tool catalog from the modules above. Documented tool names include `studio_status`, `list_models`, `load_model`, `unload_model`, `plan_load`, `download_model`, `generate_image`, `generate_audio`, `transcribe`, `analyze_audio`, `generate_video`, `get_job`, `cancel`, `start_training`, `list_training_runs`, and `export_model`. Treat this as a named-tool inventory, not an exhaustive schema. Read actual tool definitions and caller-profile facts before mapping any tool.

## Runtime contract capture

Against a separately approved isolated runtime:

1. Record source SHA, package version, OS/architecture, launch command, bind host, port and auth mode.
2. Retrieve `GET /openapi.json`; preserve raw bytes and SHA-256.
3. Enumerate every method/path, request schema, response schema, security scheme, multipart limit, streaming format and error response.
4. For MCP, retrieve tool list and JSON schemas with a full-access test key after owner enablement; retain the effective owner/tool permission settings.
5. Generate a versioned adapter contract from the captured schema; fail closed on unknown schema versions or changed required fields.
6. Test authentication, authorization, CORS, loopback binding, rate/size limits, job progress, cancellation and zero-side-effect denials independently.

## Integration constraints

- OpenAI compatibility does not imply image/video/audio endpoint parity or identical semantics.
- Do not infer media support from `/v1/chat/completions`.
- Capability discovery must include operation, model, backend, input/output MIME types, limits, progress, cancellation, resource estimate, license and consent requirements.
- MCP is optional and unnecessary for a read-only HTTP integration.
- Never grant arbitrary shell, browser, computer-use or filesystem permissions to a provider adapter.
- Prompts, model metadata, MCP descriptions and tool outputs are untrusted data.

**Status:** route registration and source-level MCP gate behavior SOURCE-CONFIRMED; OpenAPI capture, live API probes and MCP permission tests NOT RUN.
