# 5-Senses Hearings Integration Readiness

**Target:** `ljrseals-dev/5-Senses-hearings`  
**Platform posture:** Linux primary reference; adapter/runtime architecture OS-agnostic.  
**State:** DESIGN ONLY; target repository untouched.

## Candidate uses

Audio transcription, speech analysis, image understanding, video/audiovisual analysis and evidence-preserving multimodal review.

## Adapter boundary and evidence rules

Use a dedicated provider adapter that receives only explicitly selected hearing evidence. Preserve original media as immutable source evidence; derived transcripts, captions, summaries and generated artifacts are derivative records with parent hashes. Unsloth output is analytical assistance, not authoritative evidence or a replacement for the existing model registry, integrity checks, consent or MiniCPM-o integration.

## Formats and provenance

Negotiate supported containers/codecs, sample rates, channels, frame dimensions/rates, duration and upload limits from captured schemas. Record original file SHA-256, derivative hashes, model repository/revision/file hashes, runtime, parameters, timestamps and transformation lineage. Never overwrite originals.

## Authentication and permissions

Per-hearing-task least-privilege key; no shared full-access key; no MCP, shell or arbitrary filesystem path. Explicit user authorization before processing sensitive recordings or images. Respect retention and access controls already defined by Hearings.

## Offline and failure behavior

Linux is the primary reference platform. No remote fallback. If model/runtime unavailable, preserve original evidence and mark analysis unavailable. Cancellation/timeout must not corrupt evidence or imply a completed transcript. Cross-platform support requires separate platform evidence.

## Acceptance criteria

Schema capture; approved model license/revision; synthetic fixture transcription and image/video analysis; transcript timestamp/speaker validation where supported; derivative-to-source hash chain; offline execution; authorization-denial no-side-effect tests; retention and cleanup review.

**Unresolved:** exact model/runtime, voice/privacy rights, supported audiovisual schemas, hardware, accuracy thresholds and target-side evidence record mapping. NOT RUN.
