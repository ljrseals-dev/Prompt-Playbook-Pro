# Filmtool Integration Readiness

**Target:** `ljrseals-dev/filmtool`  
**State:** DESIGN ONLY; target repository untouched.

## Candidate uses

Image assets, video generation, speech/audio generation, transcription and bounded creative task orchestration. Unsloth must be an optional provider, not the timeline, compositor, renderer or media project authority.

## Adapter boundary and formats

Use a Filmtool-owned provider adapter over a schema-pinned local API client. Accept only explicit image/audio/video inputs and validated output artifacts. Formats, codecs, dimensions, frame rates, durations, sample rates and size limits must be negotiated from captured schemas and verified media probes; no format support is presumed from model names.

## Authentication and permissions

Per-Filmtool least-privilege credential; no full-access key or MCP. Only allowlisted generation/transcription operations. No arbitrary provider-side paths, shell, browser, computer use or shared app tools. User approval precedes generation and any model load/download.

## Offline and failure behavior

Loopback provider only. If unavailable/offline, mark provider unavailable; do not fall back to cloud. Timeouts remain UNKNOWN until job state is observed. Cancellation requires terminal confirmation. Partial artifacts are quarantined/deleted only under Filmtool's own approved cleanup policy.

## Acceptance criteria

- Captured OpenAPI digest and operation schemas.
- Approved model revision/license and file hashes.
- Bounded short synthetic generation and transcription.
- Validated playable outputs and metadata.
- Timeline import/export round trip.
- Job cancellation, resource limits, provenance and no-side-effect denial tests.
- Offline behavior and no hidden download/fallback.

**Unresolved:** exact OpenAPI schemas, model/license choices, supported codecs, host hardware, native runtimes and Filmtool-side staging/permission implementation. NOT RUN.
