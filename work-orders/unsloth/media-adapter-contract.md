# Work Order — Provider-Neutral Media Adapter Contract

Work order: PPP-UNSLOTH-MEDIA-ADAPTER-CONTRACT-001  
Status: DESIGN ONLY — NO CODE AUTHORIZED

## Objective

Define provider-neutral job interface without assuming endpoint parity or GUI dependency.

## Proposed capability model

chat; image.generate; image.edit; video.generate; video.restyle; audio.tts; audio.asr; audio.music; audio.separate; voice.clone; training.lora.

Expose a capability only when pinned schema and live model/runtime discovery confirm it.

## Adapter contract

Provider metadata: provider ID, server version, source revision, API schema digest, base URL and auth mode.

Model metadata: provider model ID, immutable revision, task, format, quantization, license status, provenance, artifact hashes, supported input/output formats and resource estimates.

Job lifecycle: validate, submit, obtain provider job ID, poll status, cancel if supported, collect artifacts, validate outputs and record provenance. Unknown cancellation semantics are unsupported, not simulated.

Artifact record: content hash, media type, byte size, dimensions/duration/sample rate/frame rate, source job, provider/model revision, parameters, timestamps, license/consent and validation result.

Error taxonomy: unsupported capability, schema mismatch, auth failure, resource unavailable, OOM, timeout, cancellation, invalid media, provider crash and artifact validation failure.

## Invariants

Provider optional; no Unsloth GUI dependency; no automatic model download; no guessed endpoint/payload; loopback default; no output marked verified without validation evidence; voice cloning requires source-voice authorization; generated imagery cannot replace scientific measurements; model output cannot authorize actions.

Acceptance: derive concrete schemas from pinned OpenAPI or official MCP schema, then mock and real provider contract tests. This work order does not authorize implementation.
