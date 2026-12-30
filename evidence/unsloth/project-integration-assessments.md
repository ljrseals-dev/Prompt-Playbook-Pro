# Project-Specific Unsloth Integration Assessments

Assessment date: 2026-12-30. Read-only inspection of main-branch README files and repository metadata. No target repository modified.

## Baselines inspected

| Project | Main SHA | Observed architecture / current capability |
|---|---|---|
| Lux | f106aa4f564d843c91e5f28b442f45e6d5e0f554 | Python 3.8+, dependency-free lighting toolkit; spectral CSV, CCT/Duv, gel, flicker, camera and key/fill analysis |
| Filmtool | 7b12948d597bf1a62d76464a1c9e082026b5fe14 | Local-first filmmaking toolkit; OTIO timeline; pluggable renderer; FFmpeg, audio mix, optional faster-whisper ASR; OpenAI-compatible optional LLM assistance |
| 5-Senses Hearings | 2cd41bab38191a05e628c25520372898aec1cdb2 | Local transcript memory; optional faster-whisper, ONNX speaker embeddings and audio classification; consent-gated microphone bridge; local model registry |
| Cryptnode | c9945a243278fb9e988d9e3cdf7932c68d195db5 | Evidence-first defensive security library; existing portable OpenAI-compatible inference gateway; loopback default; auth for non-loopback; request/response limits; streaming rejected |

## Lux — HIGH priority

Potential benefit: optional AI-generated visual reference boards, lighting mood exploration, image editing and video reference clips.

Hard boundary: Lux remains authoritative for measured spectral inputs, CCT, Duv, flicker, camera assessments and scientific calculations. Generated imagery is illustrative, never measurement evidence.

Recommended integration: optional creative-provider adapter at application boundary; register generated artifacts with provenance, model revision, output hash and AI_REFERENCE classification.

Do not modify numerical methods, accept generated pixels as measured SPD, use reference imagery to certify color accuracy or add mandatory Unsloth dependencies.

Decision: design review only after model/license review. No implementation approved.

## Filmtool — HIGH priority

Potential benefit: optional image-to-video, text-to-video and sound generation as external render stages. Filmtool already has an OTIO canonical timeline, pluggable renderer, FFmpeg media pipeline, audio mixing, structured StageResult, local ASR and explicit output-overwrite protection.

Recommended integration: provider-neutral optional generation backend after contract review. Treat generation as a resumable job, register media into Filmtool's media registry and produce explicit StageResult. Preserve OTIO as timeline authority; use FFmpeg/OTIO for editing and final assembly. Probe media before import.

Do not replace FFmpeg, OTIO, ASR or audio chain; never overwrite exports without approval; do not claim synchronized audio without checking timestamps.

Decision: strongest media integration candidate. Map generation jobs to existing stage/artifact contracts. No implementation approved.

## 5-Senses Hearings — HIGH priority

Potential benefit: optional local speech synthesis, speech recognition and audio generation provider.

Preserve existing local-first model registry with pinned revisions/licenses/provenance/checksums; no automatic downloads; consent notice and server-side consent enforcement; local-only bridge; deletion/discard on consent withdrawal. Existing faster-whisper and ONNX remain first-class.

Recommended integration: provider adapter behind existing speech/recognition interfaces, with separate task discovery for TTS, ASR, separation and music. Linux primary reference, OS-agnostic architecture. Voice cloning requires documented source-voice authorization.

Do not replace MiniCPM-o or existing capabilities; weaken consent enforcement; treat browser checkbox as proof of consent; claim accuracy from mocked tests.

Decision: optional adapter study only after exact model licenses, schemas and host validation.

## Cryptnode — MEDIUM priority

Potential benefit: local GGUF inference provider for defensive summarization and evidence triage.

Existing architecture: dependency-free Python inference gateway forwards a limited OpenAI-compatible API surface to a separately managed local inference server. Loopback default, authentication for non-loopback, request/response limits, streaming rejected. Model output is untrusted and cannot authorize actions or become verified evidence.

Recommended integration: test Unsloth as an alternative upstream provider behind the existing gateway contract, only for already-supported request subset. Record provider/model revision and raw output provenance. Keep inference read-only and offline-capable.

Do not add command execution, computer use, remediation, scanning or external network access; allow model output to authorize operations; bypass authorization host; replace gateway.

Decision: assessment only. High-risk operations remain disabled.

## Overall recommendation

Priority for future implementation design: Filmtool media job adapter, Lux reference asset adapter, 5-Senses per-task speech/audio adapter, Cryptnode restricted chat provider. This reflects architectural fit, not readiness. Every integration remains optional and separately reviewed.

Acceptance: assessments are grounded in inspected main-branch READMEs and SHAs. Full source audits, test reruns, adapter code, runtime tests and performance validation NOT RUN.
