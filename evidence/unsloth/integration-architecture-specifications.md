# Integration Architecture Specifications

**Purpose:** implementation-ready boundaries for future adapters. No target repository is modified by this document.

## Shared provider contract

Define provider discovery, operation capabilities, resource preflight, job submission, status/progress, cancellation, artifact retrieval, provenance and structured errors as independent interfaces. Every request carries a caller-generated correlation ID. Every artifact records provider/version, upstream source pin, model repository/revision, file hashes, license decision, runtime/backend, parameters, timestamps and parent input hashes.

The provider must not silently download models. Model selection returns a plan; download/load requires explicit authorization and integrity verification. No capability is advertised as available until a corresponding evidence record exists.

## Filmtool — media provider

- Implement distinct image, video, audio-generation, ASR and audio-processing adapters.
- Map provider jobs to Filmtool's typed stage results; preserve timeline/render ownership inside Filmtool.
- Normalize states: queued, starting, running, cancelling, cancelled, succeeded, failed, unknown.
- Cancellation is a request, not proof of termination; poll/confirm terminal state and clean up partial artifacts.
- Store generated media in Filmtool-managed staging, not provider-owned arbitrary paths. Validate MIME, dimensions, duration, codec and file size.
- Persist provenance and provider parameters alongside artifact references.
- OpenAI-compatible chat endpoints must not be treated as media endpoints. Discover operation-specific APIs from pinned OpenAPI.
- Enforce resource preflight for VRAM/RAM/disk/concurrency and explicit model revision selection.

## Lux — artistic reference only

AI-generated imagery may be used as mood boards, lighting concepts or visual references. It must never be presented as measured illuminance, spectral power distribution, calibrated color, CRI/TM-30, chromaticity or physically measured light data. Store generated references in a separate non-scientific asset class with a visible synthetic provenance marker. Calibrated measurements and scientific calculations remain independent authoritative data.

## 5-Senses Hearings — optional multimodal provider

- Linux is the primary reference platform; adapter interfaces remain OS-agnostic.
- Preserve the existing model registry, integrity verification, user consent and MiniCPM-o integration.
- Register provider/model metadata only after license, revision and artifact integrity checks.
- Keep audio/video/image processing opt-in and scoped to the hearing task.
- No automatic fallback to remote providers and no unverified cross-platform claims.

## Cryptnode — restricted chat-only provider

- Expose only explicitly allowlisted chat/completion operations.
- No MCP, shell, browser, filesystem, computer-use, autonomous agent or offensive-security operations.
- No permission inheritance from the Studio UI or other connectors.
- Route only defensive content through policy-checked application interfaces; reject unknown operation names.
- Network disabled by default; local loopback connection requires explicit configuration and authentication where available.

## StackAlign

No changes. Future interoperability may be documented only after a separate work order and review. Do not introduce runtime dependencies or alter its backup, update or security architecture in this task.

## Cross-project boundary

All target projects remain untouched. This repository stores specifications and acceptance evidence only.
