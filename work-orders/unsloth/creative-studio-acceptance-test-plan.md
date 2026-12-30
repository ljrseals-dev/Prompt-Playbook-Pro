# Work Order — Creative Studio Reproducible Acceptance Test Plan

**ID:** `PPP-UNSLOTH-CREATIVE-STUDIO-ACCEPTANCE-002`  
**Parent:** `PPP-UNSLOTH-CREATIVE-STUDIO-CONTINUATION-002`  
**Branch:** `ppp/unsloth-upstream-research`  
**State:** WRITTEN — NOT COMPILED/RUN. All tests below are NOT RUN.  
**Safety:** execution requires separate approval and a characterized disposable host. This plan does not authorize installation, downloads, privileged commands, Docker or sandbox experiments.

## Evidence envelope

For every test retain: test ID, UTC timestamp, operator, host/OS/architecture, source and binary hashes, exact command/request, redacted stdout/stderr, exit code, API response, resource telemetry, artifact hashes and verdict. Never store credentials or private voice/media inputs.

Set `BASE=http://127.0.0.1:<approved-port>` only after an approved local runtime is available. Replace placeholders with actual host/port; do not expose the listener externally.

| ID | Preconditions and exact command/request | Expected result | Failure conditions | Evidence | Execution |
|---|---|---|---|---|---|
| T01 Backend health | Approved backend running loopback. `curl --fail --silent --show-error "$BASE/api/health"` | Health response identifies a ready backend | Non-2xx, wrong listener, crash or dependency failure | command, response, listener table, logs | NOT RUN |
| T02 Desktop/backend lifecycle | Approved desktop build. Launch using documented app entry point; close app; inspect process tree and listening sockets | Backend starts/stops predictably; no orphan listener/process | orphan, privilege escalation, unexpected listener | process tree, socket table, logs | NOT RUN |
| T03 API schema | Backend running. `curl --fail --silent --show-error "$BASE/openapi.json" -o openapi.json` then `sha256sum openapi.json` | Raw schema retained and hashed; route/auth contract inventory generated | Missing schema, undocumented route drift, insecure auth | schema, hash, generated diff | NOT RUN |
| T04 Model discovery/load | Approved immutable model already staged. `GET $BASE/api/models` (confirm exact query/filter schema in OpenAPI); then `POST $BASE/api/inference/load` with schema-derived request | Exact revision discovered and loaded with traceable status | Mutable/unlicensed revision, wrong kind, resource overrun, unapproved download | requests/responses, process/VRAM trace, model manifest | NOT RUN |
| T05 GGUF inference | Approved GGUF staged; torch-free environment. `POST $BASE/v1/chat/completions` with a schema-valid synthetic chat request | Bounded completion; expected llama.cpp backend; no torch package/library/process | hidden torch import, malformed template, timeout, unbounded memory | request/response, package/import/process inventory | NOT RUN |
| T06 Image generation/edit | Approved model/revision/license and sufficient resources; exact image operation identified from captured OpenAPI | Valid image with provenance, MIME and dimensions | Unsupported route/model, license violation, invalid artifact, resource exhaustion | API trace, artifact metadata/hash, telemetry | NOT RUN |
| T07 Video generation/cancel | Approved video model; synthetic short prompt; route from `routes/video.py` or captured OpenAI video schema | Job reaches terminal state; cancel request stops work and cleans partial artifacts | false cancelled state, worker persists, leaked files/processes | job IDs, state timeline, process/disk trace | NOT RUN |
| T08 Audio generation/transcription | Approved audio model and synthetic audio. Use `POST $BASE/v1/audio/speech` and `POST $BASE/v1/audio/transcriptions` with exact schema-derived multipart/JSON fields | Correct MIME/sample rate and bounded output/transcript | codec mismatch, unsupported model, secret/audio leakage | request/response, media metadata/hash | NOT RUN |
| T09 Voice consent | Authorized test voice and explicit consent fixture. Attempt generation with absent, invalid, revoked and valid consent | Unauthorized cases denied before side effects; authorized case follows policy | Any unauthorized generation or missing audit record | consent fixture IDs, denial traces, artifact inventory | NOT RUN |
| T10 MCP permissions | MCP enabled only in disposable test environment with harmless sentinel tools. Send MCP `tools/list` and `tools/call` requests using valid full-access test key; repeat tool Off/Ask/Allow | Disabled tool hidden and denied; Ask requires approval; no denied side effects | bypass, permission inheritance, side effect on denial | tool list, calls, approval and sentinel logs | NOT RUN |
| T11 Integrity/revision | Approved test artifact and pinned manifest. `sha256sum <artifact>`; compare with manifest and immutable model revision | Hash/revision/license linkage matches exactly | mismatch, mutable ref, missing provenance | manifest, command output | NOT RUN |
| T12 Resource exhaustion/recovery | Disposable host with explicit quotas. Submit bounded concurrency/size requests through captured schema | Predictable rejection/recovery; no runaway children/disk growth | OOM/host instability, orphan worker, corrupt state | telemetry, logs, before/after inventory | NOT RUN |
| T13 Offline operation | Approved artifacts staged; isolate network after staging | Selected cached operation works without undeclared network access | hidden fetch, silent fallback, misleading ready state | network trace and logs | NOT RUN |
| T14 Cross-platform | Separate approved hosts per OS/architecture; repeat relevant tests | Independent evidence per platform | extrapolation from another OS or missing native dependency | host manifests and per-platform results | NOT RUN |
| T15 Provenance/reproducibility | Fixed prompt/input, immutable model revision, runtime and parameters | Complete provenance; deterministic expectations stated accurately | missing parent hash, unrecorded parameter, false deterministic claim | manifests, output hashes, diff | NOT RUN |

## Route and schema notes

- Health path `/api/health` is used by the pinned installer health check.
- Model inventory is registered at `/api/models`; inference model load is registered at `/api/inference/load`.
- Chat completion is registered under `/v1/chat/completions`.
- Video Studio generation is registered under `/api/inference/video/generate`; cancellation under `/api/inference/video/generate/cancel`.
- Audio speech/transcription are registered under `/v1/audio/speech` and `/v1/audio/transcriptions`.
- For image generation, exact route and payload must be read from captured OpenAPI; do not invent a request schema.
- T10 requires the owner to enable MCP in the disposable instance; production MCP must remain off unless explicitly approved.

## Acceptance gate

No test is PASS without its evidence envelope. The requests above identify source-confirmed paths where available; request bodies and multipart schemas must be generated from the pinned runtime OpenAPI before execution. This work order does not authorize installation or runtime execution.

## Explicitly excluded

No model or release asset download, package installation, PyTorch/CUDA/driver/runtime/system-package changes, privileged scripts, Docker execution, network exposure, voice cloning, production data or target-repository modification.
