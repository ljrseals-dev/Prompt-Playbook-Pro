# Work Order — Provider-Neutral Unsloth Runtime Adapter

**ID:** `PPP-UNSLOTH-RUNTIME-ADAPTER-001`  
**Parent:** `PPP-UNSLOTH-CREATIVE-STUDIO-LEARNING-INTEGRATION-001`  
**Status:** DESIGN GATE — implementation deferred until pinned API schema audit

## Objective

Define an optional provider adapter that can communicate with Unsloth Studio without making applications depend on its desktop GUI or internal runtime.

## Required interfaces

- Provider discovery and version handshake.
- Health and readiness.
- Model inventory and model-kind discovery.
- Capability discovery by model/task.
- Request validation against captured OpenAPI schemas.
- Job creation, status, cancellation (only where supported).
- Timeouts, retries with idempotency safeguards, error normalization.
- Output artifact registration and provenance.
- Resource/queue monitoring when exposed by an authenticated supported interface.

## Hard constraints

- Do not invent endpoints or JSON schemas.
- Treat chat, image, video, speech, transcription, voice and training as independent capabilities.
- Use the official OpenAPI document and source route definitions for each endpoint.
- Do not expose filesystem paths from the provider as application paths.
- Do not assume that a remote path is readable by the Studio process.
- Do not make an Unsloth installation mandatory.
- Loopback-only default; no LAN/public exposure by default.
- No command execution, browser/computer-use, or unrestricted MCP tools.
- Voice cloning requires explicit authorization and consent provenance.

## Acceptance

- Contract tests against a pinned Studio version.
- Provider unavailable test confirms host application remains functional.
- Unsupported capability returns a typed error without side effects.
- Authentication, path traversal, upload size, timeout, cancellation, concurrent jobs and malformed outputs are tested.
- Artifacts record provider version, model ID/revision/hash, request parameters, timestamps, output hashes and license/provenance status.
