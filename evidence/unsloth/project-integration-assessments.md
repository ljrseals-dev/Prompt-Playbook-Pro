# Project-Specific Unsloth Integration Assessments

Assessment date: 2026-12-30. Read-only source inspection at the recorded main SHAs. No target repository modified.

## Baselines inspected

| Project | Main SHA | Source surfaces inspected |
|---|---|---|
| Lux | f106aa4f564d843c91e5f28b442f45e6d5e0f554 | README, input contracts, science methods, color/lighting/analysis modules and colorimetry tests |
| Filmtool | 7b12948d597bf1a62d76464a1c9e082026b5fe14 | README, StageResult, renderer, render manager, media ingestion, project persistence, audio chain, OTIO timeline, optional LLM client/docs |
| 5-Senses Hearings | 2cd41bab38191a05e628c25520372898aec1cdb2 | README, local model registry, ASR/recognition, microphone bridge, local/offline model docs |
| Cryptnode | c9945a243278fb9e988d9e3cdf7932c68d195db5 | README, inference gateway config/server/hardware probe, authorization engine, adapter authorization gate and adapter contracts |

## A. Lux — HIGH priority

**Existing architecture:** Python toolkit with strict spectrum contracts and explicit validity states. Colorimetry uses the Wyman-Sloan-Shirley analytic CMF approximation, not official CIE tabulated data; XYZ uses piecewise-linear spectrum and midpoint quadrature. CCT/Duv use a Planckian-locus algorithm. Lux documents that CRI, TLCI and TM-30 are not implemented. Lighting comparison combines fixture records, camera assessment, gel guidance and recommendations; imported fixture provenance can remain UNKNOWN/UNVERIFIED.

**Potential benefit:** optional AI-generated visual reference boards, lighting mood exploration, image editing and video reference clips.

**Hard boundary:** Lux remains authoritative for measured spectral inputs, CCT, Duv, flicker, camera assessments and scientific calculations. Generated imagery is illustrative, never measurement evidence. AI outputs must not be ingested as measured SPD, instrument output or validated colorimetric reference.

**Recommended integration:** optional creative-provider adapter at the application boundary; register generated artifacts with provenance, model revision, prompt/settings, output hash and AI_REFERENCE classification. Keep measured, calculated, heuristic and generated reference fields distinct.

**Do not:** modify numerical methods; accept generated pixels as measured SPD; use generated reference imagery to certify color accuracy; add mandatory Unsloth dependencies.

**Decision:** design review only after model/license review. No implementation approved.

## B. Filmtool — HIGH priority; strongest media candidate

**Existing architecture:** OTIO is the canonical timeline. StageResult distinguishes EXECUTED_PROCEDURALLY, EXECUTED_NEURALLY, SKIPPED and FAILED. Renderer is pluggable; FFmpegRenderer tests actual GPU encode/filter capability instead of assuming hardware support. RenderManager is resumable/content-addressed and refuses overwrites unless explicitly approved. Project persistence uses atomic writes and snapshots/recovery. Media ingestion probes with ffprobe and records SHA-256, size, stream codecs, dimensions, duration, sample rate and channels. AudioChain provides non-destructive FFmpeg filter composition.

**Existing LLM boundary:** optional OpenAI-compatible chat client is disabled by default, loopback by default, no model downloads, no media attachments, no tool/function calling, and model output is advisory text only. Remote endpoints require explicit opt-in and HTTPS.

**Potential benefit:** optional image-to-video, text-to-video and synchronized audio generation as external render stages.

**Recommended integration:** provider-neutral optional generation backend after contract review. Represent generation as a resumable job and map results into StageResult; register returned media through existing media ingestion/provenance flow. Preserve OTIO as timeline authority; use FFmpeg/OTIO for editing and final assembly. Probe output before import and store provider/model revision, job ID, generation parameters, source inputs and artifact hashes.

**Do not:** replace FFmpeg renderer, OTIO, ASR, audio chain or render manager; overwrite existing exports without explicit approval; treat OpenAI chat API as media API; claim synchronized audio without probing actual streams and timestamps.

**Decision:** strongest media integration candidate. Map Unsloth job lifecycle to existing stage/artifact contracts. No implementation approved.

## C. 5-Senses Hearings — HIGH priority; preserve local registry and consent

**Existing architecture:** model registry registers already-staged local model directories only. It requires pinned revision, license ID, provenance, caller-supplied SHA-256 per file and quota checks; it rejects symlinks, unknown extensions and pickle/PyTorch checkpoint extensions (.pkl, .pickle, .pt, .pth). It does not download models. FasterWhisperBackend accepts only an existing local directory and refuses model identifiers to prevent implicit downloads. Legacy MFCC/DTW recognizer is separate and constrained-vocabulary, not general ASR.

**Microphone boundary:** local browser app binds to 127.0.0.1, checks Host/Origin, requires an explicit recording-consent request header and caps WAV upload to 30 seconds. Checkbox is only acknowledgement, not proof all participants consented; capture is stopped/discarded on withdrawal. Audio is not retained for playback in the current UI.

**Potential benefit:** optional local TTS, ASR, voice and separation providers.

**Recommended integration:** adapter behind current speech/recognition interfaces with per-task capability discovery. Preserve Linux as primary reference and OS-agnostic adapter design. Preserve existing MiniCPM-o and other current hearing capabilities; Unsloth is optional and must not replace them. Require documented source-voice authorization for cloning and maintain local model registry provenance/hash/consent requirements.

**Do not:** replace MiniCPM-o or existing recognition; weaken consent; treat checkbox as proof of consent; automatically resolve/download models; allow remote microphone access by default.

**Decision:** viable optional adapter study after exact model variants/licenses, pinned revisions, API schemas and host validation. No implementation approved.

## D. Cryptnode — MEDIUM priority; restricted local chat provider

**Existing architecture:** dependency-free Python gateway forwards only GET /v1/models and non-streaming POST /v1/chat/completions to a configured OpenAI-compatible upstream. Defaults: gateway 127.0.0.1:8090, upstream 127.0.0.1:8000/v1, 60-second timeout, 1 MiB request cap, 8 MiB response cap. Non-loopback bind requires gateway API key; remote upstream requires explicit opt-in and HTTPS. Streaming returns HTTP 501. Gateway does not execute tools, select models, download weights or treat model output as evidence. Health endpoint indicates process health only, not upstream readiness. Host capability detection is non-invasive and only checks command presence.

**Authorization architecture:** shared authorization engine is default-deny/fail-closed, records audit events and explicitly says path checks are application-level, not OS sandbox. Adapter gate requires exact operation/path/root/approval binding; supplied authorization assertion is not itself authenticated by the gate. Adapter contracts require pinned identity, provenance, input/output hashes, independent verification status and zero side effects on denial.

**Potential benefit:** Unsloth as an alternative local upstream provider for defensive summarization/evidence triage, only for already-supported chat subset.

**Recommended integration:** test behind the existing gateway's OpenAI-compatible upstream configuration. Preserve current default loopback, authentication, request/response limits and explicit remote opt-in. Model output stays untrusted; it cannot authorize operations, create evidence or invoke tools.

**Do not:** add automatic command execution, computer use, remediation, scanning, unrestricted MCP, streaming assumptions or external network access; bypass authorization host; replace gateway; treat healthz as model readiness.

**Decision:** assessment only. Defense-oriented operation; high-risk operations remain disabled.

## Overall recommendation

Priority for future implementation design: Filmtool media job adapter, Lux reference asset adapter, 5-Senses per-task speech/audio adapter, Cryptnode restricted chat provider. This reflects architectural fit, not readiness. Every integration remains optional and separately reviewed.

## Acceptance

These assessments are based on source inspection at pinned main SHAs, not just README summaries. No tests were run in this work order, and no target project repository was modified. Full regression runs, adapter code, runtime tests and performance validation remain NOT RUN.
