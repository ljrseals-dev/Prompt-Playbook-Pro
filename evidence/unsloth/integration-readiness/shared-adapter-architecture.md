# Shared Adapter Architecture

**Purpose:** provider-neutral integration layer for independent target applications.  
**Status:** DESIGN ONLY; no target repository modified.

## Architecture

Each target owns its application workflow and permissions. The shared provider package owns only Unsloth connection, schema negotiation, capability descriptors, request validation, job observation, cancellation, artifact transfer and provenance. It must not own project UI, project state, target-specific business rules or credentials.

```text
Filmtool adapter ─┐
Lux adapter ──────┤
Hearings adapter ─┼── Provider-neutral Unsloth client
Cryptnode adapter ┘       │
                          ├── OpenAPI schema registry
                          ├── Capability negotiation
                          ├── Auth/permission policy
                          ├── Job lifecycle observer
                          ├── Artifact validator
                          └── Provenance/evidence store
                                    │
                              Local Studio API
                              (loopback, optional)
```

## Interface boundaries

- **Discovery:** server identity, source revision, API schema digest and capability status.
- **Planning:** operation/model/runtime/resource/license preflight; no download or load side effect.
- **Execution:** explicit allowlisted operation, validated schema, bounded input and caller authorization.
- **Observation:** correlation ID, job ID, progress and terminal state.
- **Cancellation:** operation-specific support only; confirm terminal state and cleanup.
- **Artifact:** stage into target-controlled directory; validate format and hash.
- **Provenance:** immutable inputs, model revision/file hashes, runtime, parameters, job and output hashes.

## Shared security policy

Loopback only; no public/LAN exposure; MCP disabled; no arbitrary shell/browser/computer-use; no arbitrary filesystem paths; default-deny network; no automatic model downloads; no silent remote fallback; per-app API key and operation allowlist; bounded resource use; strict secret redaction. A target's approval does not authorize another target.

## Failure model

Unknown schema, missing revision/license, unsupported capability, unavailable runtime, resource overrun, auth denial, timeout, cancellation ambiguity, invalid artifact and hash mismatch are explicit typed failures. Denials must occur before provider submission or local side effects.

## Versioning

Version the shared client independently from provider API schema and each target adapter. Pin source commit and schema digest. Breaking provider schema changes require review and contract-version bump. Target adapters may expose only the subset their acceptance tests cover.

## Integration gate

No target integration begins until this PR's documentation is reviewed, the provider schema is captured, target repository owner approves a separate work order, and runtime/security acceptance is complete for the exact operation. This PR does not authorize target-repository changes.
