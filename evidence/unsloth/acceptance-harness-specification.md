# Unsloth Creative Studio Acceptance Harness Specification

**Work order:** `PPP-UNSLOTH-CREATIVE-STUDIO-CONTINUATION-003`  
**Upstream pin:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**State:** IMPLEMENTED — DOCUMENTATION SPECIFICATION ONLY. Harness execution NOT RUN.

## Purpose and boundary

The harness is a provider-neutral evidence collector and acceptance gate. It does not install software, fetch models, start Studio, invoke model inference, change host configuration, or grant permissions. Runtime adapters are separate, opt-in executors. A test runner must refuse to execute a workload unless its environment, operation, model revision, limits, and approval record are explicit.

## Required evidence record

Every test result must contain every field below. Unknown values are explicit `INSUFFICIENT EVIDENCE`; inapplicable fields are `NOT APPLICABLE` with a reason. Never silently omit required keys.

| Field | Required meaning |
|---|---|
| `test_id` | Stable test-case identifier and version |
| `timestamp_utc` | RFC 3339 UTC timestamp |
| `repository` | Repository under test, owner/name |
| `source_commit` | Full immutable source commit SHA |
| `binary_hash` | SHA-256 of the tested executable/package bundle; if no executable, `NOT APPLICABLE` |
| `operating_system` | Distribution/edition, version, build and kernel where applicable |
| `architecture` | Machine architecture and ABI |
| `cpu` | CPU model, core topology and relevant instruction support |
| `ram` | Installed and available system RAM, units and measurement method |
| `gpu` | Vendor, exact model, device count and driver |
| `vram` | Dedicated/shared memory, available amount and measurement method |
| `runtime` | Exact runtime and version(s), including native runtime |
| `accelerator` | CPU/CUDA/ROCm/Vulkan/Metal/MLX/other and exact version where applicable |
| `model_repository` | Exact model repository identifier |
| `model_revision` | Immutable model repository commit/revision |
| `model_file_hashes` | Per-file SHA-256 manifest; no weights means empty with reason |
| `exact_command_or_request` | Exact argv or redacted HTTP/MCP request, including schema digest |
| `redacted_logs` | Redacted stdout/stderr/service logs and log digest or retained evidence reference |
| `exit_code` | Process exit code; for API operation record HTTP/MCP outcome and explain null |
| `resource_measurements` | Timestamped CPU, RAM, VRAM, disk, I/O, process and duration measurements |
| `artifact_hashes` | SHA-256 and metadata for every output; empty with reason if no artifact |
| `verdict` | PASS, FAIL, BLOCKED, NOT RUN, or INSUFFICIENT EVIDENCE |
| `limitations` | Known gaps, fixture constraints, unsupported claims and deviations |

Also retain the approval/work-order ID, operator, test harness version, API schema digest, model license evidence, network policy, job IDs, cancellation timeline, parent-input hashes and artifact validation output. These supplementary fields do not replace the mandatory envelope.

## Harness components

1. **Identity collector:** records source commit, release, executable/package digest and build metadata without modifying the host.
2. **Environment collector:** records OS/architecture, CPU/RAM/GPU/VRAM/driver, storage, runtime and accelerator. Missing hardware data blocks hardware qualification.
3. **Dependency inventory:** captures installed package metadata, native libraries, subprocesses and loaded modules. A package-list-only result does not prove absence of dynamically loaded components.
4. **Schema recorder:** stores raw OpenAPI JSON and SHA-256, server version, API prefix, security schemes and capture timestamp. MCP tool schemas are captured separately.
5. **Model manifest verifier:** requires immutable repository revision, per-file SHA-256, license reference, source provenance and companion-file mapping. Hash equality is identity evidence, not trust.
6. **Resource sampler:** records time-series CPU/RAM/VRAM/disk and process counts at a declared interval, with measurement source and sampling limitations.
7. **Job observer:** records submission, provider job ID, queued/running/cancelling/terminal transitions, polling interval, timeout and cancellation response. A cancel acknowledgement is not proof of termination.
8. **Artifact validator:** hashes outputs and validates declared MIME, container/codec, dimensions, duration, frame rate, sample rate and provenance as applicable.
9. **Evidence writer:** emits immutable, redacted records and a machine-readable index; never stores credentials or private source media by default.
10. **Verdict engine:** applies explicit acceptance predicates. Missing evidence never becomes PASS.

## Verdict rules

- **PASS:** all required evidence exists and every acceptance predicate passed.
- **FAIL:** a predicate was tested and failed, including a security denial that caused side effects.
- **BLOCKED:** a required approval, dependency, host capability, license or schema is unavailable.
- **NOT RUN:** test was specified but no execution occurred.
- **INSUFFICIENT EVIDENCE:** a result exists but cannot substantiate the claimed capability.
- Source inspection is `SOURCE-CONFIRMED`, never a runtime PASS.
- Documentation is `WRITTEN — NOT COMPILED/RUN`, never implementation or acceptance.

## Reproducibility

Pin source commit, executable digest, API schema digest, model repository/revision/file hashes, runtime/accelerator versions, request parameters, seed where supported, fixture hashes, locale/timezone, and relevant environment variables (redacted). Distinguish deterministic byte-for-byte reproduction from semantic/quality reproducibility. Do not promise determinism where GPU kernels, sampling, concurrency or runtime behavior prevent it.

## Failure taxonomy

`SOURCE_MISMATCH`, `BINARY_INTEGRITY`, `SCHEMA_MISMATCH`, `AUTHENTICATION`, `AUTHORIZATION`, `POLICY_DENIAL_SIDE_EFFECT`, `MODEL_PROVENANCE`, `LICENSE_UNKNOWN`, `DEPENDENCY_MISSING`, `TORCH_BOUNDARY`, `UNSUPPORTED_BACKEND`, `RESOURCE_PREFLIGHT`, `OOM`, `TIMEOUT`, `CANCEL_NOT_TERMINAL`, `PROCESS_LEAK`, `ARTIFACT_INVALID`, `HASH_MISMATCH`, `NETWORK_POLICY`, `LOG_SECRET_LEAK`, `REPRODUCIBILITY_GAP`, `HARNESS_ERROR`.

## Current acceptance state

The evidence schema and process are documented. No runner, Studio server, model or hardware test was executed. The harness is not yet a runtime implementation. See [acceptance test plan](../../work-orders/unsloth/creative-studio-acceptance-test-plan.md).
