# Work Order — Creative Studio Reproducible Acceptance Test Plan

**ID:** `PPP-UNSLOTH-CREATIVE-STUDIO-ACCEPTANCE-002`  
**Parent:** `PPP-UNSLOTH-CREATIVE-STUDIO-CONTINUATION-002`  
**Branch:** `ppp/unsloth-upstream-research`  
**State:** WRITTEN — NOT COMPILED/RUN. All tests below are NOT RUN.  
**Safety:** execution requires a separate approval and a characterized disposable host. This plan does not authorize installation, downloads, privileged commands, Docker or sandbox experiments.

## Common evidence envelope

For every test retain: test ID, UTC timestamp, operator, host/OS/architecture, source and binary hashes, exact command/request, redacted stdout/stderr, exit code, API response, resource telemetry, artifact hashes and verdict. Do not store credentials or private voice/media inputs.

| ID / test | Preconditions | Exact command or API request | Expected result | Failure conditions | Evidence | Execution |
|---|---|---|---|---|---|---|
| T01 Backend startup/health | Approved isolated runtime; pinned environment | `curl --fail --silent --show-error http://127.0.0.1:<port>/health` (resolve exact route from pinned OpenAPI first) | Authenticated/expected health response, listener loopback | Wrong route, external bind, crash, dependency import error | startup log, listener table, response | NOT RUN |
| T02 Desktop/backend lifecycle | Approved desktop host; signed artifact separately approved | Launch via documented desktop entry point; close UI; inspect child processes | Backend starts/stops predictably; no orphan process | orphan, privilege escalation, unexpected network listener | process tree and logs | NOT RUN |
| T03 API schema | Backend running | `curl --fail http://127.0.0.1:<port>/openapi.json -o openapi.json` | Schema captured and hash recorded; required routes match inventory | schema absent, undocumented route drift, insecure auth | schema, SHA-256, diff | NOT RUN |
| T04 Model discovery/load | One approved, pinned model staged | `curl -X GET http://127.0.0.1:<port>/<verified-model-list-route>`; then documented load request from schema | Exact revision discovered; load returns traceable state | mutable revision, license unknown, resource overrun, load mismatch | request/response, process and VRAM trace | NOT RUN |
| T05 GGUF inference | Approved GGUF staged; torch-free profile isolated | Submit schema-derived chat completion request to `/v1/chat/completions` | Bounded response; runtime evidence shows expected backend and no torch | hidden torch import, malformed template, timeout, unbounded memory | request, response, package/process inventory | NOT RUN |
| T06 Image generation/edit | Approved model/revision/license; sufficient disk/RAM/VRAM | Submit exact image operation from captured OpenAPI; synthetic input only | Valid image artifact with provenance | unsupported operation, license violation, invalid output, resource exhaustion | API trace, image metadata/hash, telemetry | NOT RUN |
| T07 Video generation/cancel | Approved video model; short synthetic input | Create job using captured video schema; issue documented cancel request; poll job | Cancellation reaches terminal state; partial artifact cleanup verified | job remains active, false cancelled state, leaked process/files | job IDs, state timeline, process and disk trace | NOT RUN |
| T08 Audio generation/transcription | Approved audio model and synthetic audio | Submit TTS/ASR requests using exact captured schema | Correct MIME/sample rate and bounded output | codec mismatch, unsupported model, secret/audio leakage | request, response, media metadata/hash | NOT RUN |
| T09 Voice consent | Authorized test voice with explicit consent fixture | Attempt operation with absent, invalid, revoked and valid consent records | All unauthorized cases denied before side effects; authorized case follows policy | Any unauthorized generation or missing audit record | consent fixture IDs, denial traces, artifact inventory | NOT RUN |
| T10 MCP permissions | Disposable MCP server with harmless read/write sentinel tools | Exercise tool Off, Ask, Allow and Always Ask modes | Off/denied calls never execute; approval gates honored | side effect on denial, permission inheritance, tool bypass | tool logs and sentinel state | NOT RUN |
| T11 Integrity/revision | Approved test artifact with known manifest | Recompute `sha256sum <artifact>`; compare pinned manifest and revision | Exact hash/revision/license linkage | mismatch, mutable ref, missing provenance | manifest, command output | NOT RUN |
| T12 Resource exhaustion/recovery | Disposable host with explicit quotas | Submit bounded concurrency/size test; induce controlled timeout | Predictable rejection/recovery; no runaway children or disk growth | OOM/host instability, orphan worker, corrupt state | telemetry, logs, before/after inventory | NOT RUN |
| T13 Offline operation | Artifacts staged and network blocked after approval | Disable network in isolated environment; start and run selected cached workload | No undeclared network dependency; explicit offline status | hidden fetch, silent fallback, misleading ready state | network trace and logs | NOT RUN |
| T14 Cross-platform | Separate approved hosts per OS/architecture | Repeat T01–T13 per supported platform; do not emulate results across OSes | Platform-specific evidence for each matrix cell | claim based on another OS, missing native dependency | host manifests and per-platform results | NOT RUN |
| T15 Provenance/reproducibility | Fixed prompt/input, model revision, runtime and parameters | Repeat deterministic-capable operation; compare metadata and hashes | Provenance complete; deterministic expectations documented per model | missing parent hash, unrecorded parameter, false deterministic claim | manifests, output hashes, diff | NOT RUN |

## Acceptance gate

No test is PASS without its evidence envelope. Replace placeholders only after retrieving the exact route/schema from the pinned runtime. T01's health path and T04/T06–T08 operation routes are intentionally placeholders because the exact route contract was not fully captured in this source-only pass. Do not send guessed requests.

## Explicitly excluded

No model or release asset download, package installation, PyTorch/CUDA/driver/runtime installation, privileged script, Docker execution, network exposure, voice cloning, production data or target-repository modification.
