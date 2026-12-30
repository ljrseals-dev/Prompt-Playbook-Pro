# Route reconciliation — pinned source inventory

**Source:** unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6.  
**Runtime schema:** NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED.

| Surface | Source evidence | Current disposition |
|---|---|---|
| OpenAPI JSON | FastAPI app.openapi_url set to /openapi.json; JSON handler registered | SOURCE-CONFIRMED |
| Liveness | GET /api/liveness in main.py | SOURCE-CONFIRMED |
| Health | GET /api/health in main.py; may start hardware detection; detect_hardware=true requires auth | SOURCE-CONFIRMED |
| Readiness | No separate ready endpoint established; health is not per-workload readiness | UNVERIFIED |
| System telemetry | GET /api/system/live mounted from routes/system_live.py; requires authenticated subject | SOURCE-CONFIRMED |
| Model inventory | GET /api/models/local and GET /api/models/list from routes/models.py | SOURCE-CONFIRMED |
| Studio inference | inference and Studio inference routers mounted at /api/inference | SOURCE-CONFIRMED |
| OpenAI-compatible inference | inference router mounted at /v1 | SOURCE-CONFIRMED |
| Video lifecycle | generate, generate-progress, queue, generate/cancel and status routes in routes/video.py | SOURCE-CONFIRMED; worker cleanup NOT RUN |
| MCP job lifecycle | MCP status/cancel tools; job store tracks running/completed/failed/cancelled | SOURCE-CONFIRMED; runtime process cleanup NOT RUN |
| MCP gate | /mcp mounted behind StudioMcpGate; full-access API key and owner switch required | SOURCE-CONFIRMED |
| Disabled MCP tools | StudioToolAccess filters list_tools and refuses call_tool for disabled tools | SOURCE-CONFIRMED |
| API key header | XApiKeyMiddleware rewrites supported X-API-Key header to Bearer form | SOURCE-CONFIRMED |
| CORS | RemoteAccessCORSMiddleware configured | SOURCE-CONFIRMED |

Do not claim a route's request/response schema, exact auth requirement, cancellation completion, timeout behavior, or worker cleanup solely from its router prefix or tool name. Reconcile each OpenAPI operation and source handler against the adapter contract after a local schema capture.

This is a verified mount and source-handler inventory, not a complete OpenAPI operation inventory. No network request has been made.
