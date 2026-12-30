# Local API discovery — qualification 004

**Pinned source:** unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6 (v0.1.944-beta).  
**Runtime status:** NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED.

## Source-confirmed discovery mechanisms

Inspection of pinned studio/backend/main.py, routes/system_live.py, routes/models.py, routes/inference.py, routes/video.py, auth/x_api_key.py and studio_mcp modules confirms:

- FastAPI serves OpenAPI JSON at /openapi.json. The app configures app.openapi_url and registers a JSON response handler.
- GET /api/liveness is a cheap process-liveness response for desktop port validation.
- GET /api/health returns a health/capability document. Its default path may initiate background hardware detection; detect_hardware=true requires authentication and requests detection. A healthy status is not proof that every model or workload is ready.
- GET /api/system/live returns live system counters and requires the current authenticated subject.
- The models router is mounted under /api/models; source routes include /local and /list.
- Inference routers are mounted under /api/inference and /v1. Video routes include /api/inference/video/generate, /api/inference/video/generate-progress, /api/inference/video/queue, /api/inference/video/generate/cancel and /api/inference/video/status.
- Studio MCP is mounted at /mcp behind StudioMcpGate. MCP tools include status and cancel operations. Job storage tracks running/completed/failed/cancelled states; this source fact does not prove process cleanup for every workload.
- XApiKeyMiddleware accepts an X-API-Key header with the Studio key prefix and rewrites it to Bearer authorization when no non-empty Authorization header is already present.
- MCP requires the owner-enabled switch and a valid full-access Studio API key. Keyless access, UI sessions, workflow keys and inference-only keys are refused. Disabled tools are hidden from discovery and rejected on direct invocation by StudioToolAccess.
- CORS is handled by RemoteAccessCORSMiddleware. Exact effective origins depend on runtime configuration.

The backend warns that UNSLOTH_STUDIO_MCP_TOKEN is no longer used and /mcp refuses it; use the supported Studio API key flow. These are source observations, not runtime responses.

## Reproducible local capture

1. Operator explicitly supplies an existing local Studio URL. No default address or port is assumed.
2. For cheap process liveness, run tools/unsloth/host_qualification/probe_liveness.py with the exact /api/liveness URL.
3. For the OpenAPI schema, run tools/unsloth/host_qualification/capture_openapi.py with the exact /openapi.json URL.
4. Both tools permit only localhost or loopback IP literals, disable proxy use, reject redirects, send no credentials, and make one GET to an exact allowlisted path.
5. The liveness tool emits response status/content type and a bounded JSON body. The OpenAPI tool emits response status/content type, schema SHA-256, server version if present, and the schema; it rejects bodies above 8 MiB.
6. Preserve stdout as evidence using an operator-approved evidence location. The tools themselves write no files.
7. Compare captured paths and methods against the source inventory and adapter contract. Record discrepancies without silently updating the contract.

The /api/health endpoint is source-confirmed but is not called by these probes because its default path may initiate background hardware detection. No ports are scanned; no remote address is accepted; no MCP tool is invoked; no inference or generation request is submitted. Authentication-dependent capture is not attempted using credentials placed in command-line arguments.

## Discovery coverage

| Surface | Pinned-source observation | Runtime observation |
|---|---|---|
| OpenAPI | /openapi.json registered | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Liveness | /api/liveness registered | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Health/capabilities | /api/health registered; hardware detection behavior described above | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Readiness | No separate ready endpoint established; health status is not workload readiness | UNVERIFIED |
| System telemetry | /api/system/live requires authenticated subject | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Model discovery | /api/models router includes /local and /list | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Inference/jobs | /api/inference and /v1 routers; video progress/queue/cancel/status routes | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| Authentication | XApiKeyMiddleware and auth dependencies exist | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| CORS | RemoteAccessCORSMiddleware exists | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |
| MCP | /mcp gate requires owner enablement and full-access key; disabled tools are filtered/refused | NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED |

Job lifecycle, cancellation and timeout semantics require operation-specific schema, handler, worker and process evidence. Endpoint creation alone does not establish cancellation or orphan-free cleanup.
