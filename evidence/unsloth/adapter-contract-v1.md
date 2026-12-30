# Unsloth Provider Adapter Contract v1

**Contract version:** 1.0.0 (design baseline)  
**Upstream source:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Status:** WRITTEN — NOT COMPILED/RUN. Runtime schema capture NOT RUN.

## 1. Contract rules

Adapters are independent of Filmtool, Lux, 5-Senses Hearings and Cryptnode. They implement a narrow provider interface and do not import target-application internals. A provider connection is not permission to use every endpoint, model, MCP tool, filesystem path or network destination.

No request body is valid until derived from the raw OpenAPI schema or MCP tool schema captured from the exact running source revision. Source route decorators identify candidate routes, not the full wire contract. This document deliberately does not invent JSON fields or undocumented paths.

## 2. Provider identity

Required provider descriptor: provider ID, product/build version, source repository and full commit, runtime/binary digest, API prefix, API schema SHA-256, supported auth schemes, listener address, TLS state, capability catalog version and capture time. Reject unknown major contract versions. Treat missing source or schema digests as unverified.

## 3. Capability model

Capabilities are operation-specific and negotiated at connection time. Each capability descriptor records: stable operation ID; status; route/method or MCP tool name; schema digest; model kind; input/output MIME types; maximum request size; output constraints; streaming support; job lifecycle; cancellation support; auth scope; permission requirement; offline requirement; resource preflight; model/license/consent constraints; evidence reference.

Capability status is one of:
- `SUPPORTED_VERIFIED`: exact schema and successful approved conformance test exist.
- `SOURCE_CONFIRMED_UNTESTED`: pinned source contains the operation, but no runtime acceptance.
- `UNVERIFIED`: evidence is incomplete or schema not captured.
- `UNAVAILABLE`: provider/runtime cannot currently supply it.
- `DISABLED`: explicitly disabled by provider owner or local policy.
- `UNSUPPORTED`: provider explicitly lacks the operation.
Never conflate these states.

## 4. Source-confirmed API families and capture gates

| Family | Pinned-source evidence | Contract treatment |
|---|---|---|
| Health/readiness | `/api/health` in backend application | Capture response schema and distinguish liveness from readiness |
| OpenAPI | `/openapi.json` | Preserve raw schema bytes and digest before client generation |
| Model discovery/lifecycle | `/api/models`; inference router has load, validate, estimate-memory, status, progress and unload routes | Capture each operation's method, query/body schema, auth and state transitions |
| Text inference | `/api/inference` route family; streaming generation source | Capture streaming framing, errors, timeouts and partial-output semantics |
| OpenAI-compatible chat/completion | `/v1/chat/completions`, `/v1/completions`, embeddings and responses route decorators in pinned inference source | Do not assume full OpenAI parity; capture exact schemas |
| Image generation/editing | MCP `generate_image` documented; catalog identifies image workflows | Exact HTTP route and request schema remain unverified until OpenAPI capture |
| Video generation/jobs | Studio video routes include generate, progress, queue, cancel, status, load/unload; separate OpenAI video router | Capture both Studio and OpenAI route schemas and compare semantics |
| Audio generation/transcription | `/v1/audio/speech`, `/v1/audio/transcriptions`, translations and analyze route decorators | Capture multipart/raw-body limits, formats and model requirements |
| Voice operations | MCP `voices` tool documented; `generate_audio` supports reference voice concepts | Voice create/list/delete and authorization schemas must be captured; consent policy is external |
| MCP | `/mcp`; tool modules and MCP guide | Keep off by default; capture tool discovery schemas and caller profile |
| Model unloading/recovery | inference unload route and MCP `unload_model` | Verify actual release of memory/processes and error semantics |

## 5. Job lifecycle

Normalize internal states to `QUEUED`, `STARTING`, `RUNNING`, `CANCELLING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `UNKNOWN`. Preserve original provider state alongside normalized state.

A submission response is not completion. Persist provider job ID and correlation ID. Poll only at a bounded interval; apply an absolute deadline and idle timeout. Cancellation is supported only where the captured schema and implementation prove it. After a cancellation request, continue observing until a terminal state or timeout. On timeout, report `UNKNOWN`, not `CANCELLED`. Verify partial artifact cleanup independently.

## 6. Timeout and resource behavior

Each adapter operation must declare connect, response, job, idle and cancellation-confirmation deadlines. Values are deployment policy, not assumed upstream defaults. Enforce bounded concurrency, upload size, output size, disk quota, queue depth and memory preflight. Reject before submission if the declared budget cannot be met. On provider OOM/crash, mark the job failed/unknown, preserve redacted evidence, and do not retry automatically unless idempotency is proven.

## 7. Authentication and permissions

Use per-application credentials scoped to the minimum API capability. Keep credentials in the target application's secret store; never return them in logs or provenance. Do not reuse browser session cookies. Do not share full-access keys with an application adapter. MCP remains disabled; inference-only keys do not authorize MCP according to pinned source. No permission inheritance between users, projects, apps or tools.

## 8. Artifact and provenance contract

Every artifact record includes content SHA-256, byte length, declared and detected media type, codec/container or image dimensions, duration/frame rate/sample rate as applicable, parent input hashes, provider/source version, model repository and immutable revision, model-file hashes, license decision, operation parameters, job ID, timestamps and validation evidence. Never represent a provider download URL as a durable artifact identity.

## 9. Error contract

Map failures to stable categories: unsupported, disabled, unavailable, schema mismatch, authentication, authorization, rate/size limit, resource unavailable, OOM, timeout, cancellation unknown, provider failure, invalid input, artifact invalid, provenance missing and integrity mismatch. Preserve provider error code/message as untrusted diagnostic data after secret redaction.

## 10. Compatibility policy

A changed OpenAPI digest triggers review. Breaking schema changes require a new major adapter contract or explicit compatibility mapping. Unknown required fields, unknown auth behavior, unknown cancellation semantics or missing model provenance fail closed. Keep Studio-specific and OpenAI-compatible API families separate in generated clients.

**Current state:** contract designed; no OpenAPI capture, client generation, API request or conformance test performed.
