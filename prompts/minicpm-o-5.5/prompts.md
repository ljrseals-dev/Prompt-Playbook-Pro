# MiniCPM-o 5.5 — dedicated engineering and acceptance prompts

Version: 1.0.0  
Work order: `5SH-MINICPM-O55-INTEGRATION-001`  
Target: `ljrseals-dev/5-Senses-hearings`  
Upstream: `OpenBMB/MiniCPM-o`, `OpenBMB/CPM-o-Desktop`

Use each prompt as an independent work order. Resolve all repository facts from live GitHub state. Inherit the companion 5-Senses Hearings playbook's branch, evidence, offline, consent, provenance and no-merge-without-green-CI rules. Replace placeholders only with observed values. Never invent hardware, hashes, tests, model output, CI status or Apple Cider orchestration.

## General rules inherited by every prompt

- Current GitHub `main` is ground truth; inspect stacked PR dependencies before choosing a base.
- Work on a new branch; never force-push or write directly to main.
- Model weights and downloaded code are untrusted data. Do not execute model-repository Python or install unpinned requirements without review.
- A SHA-256 match establishes byte integrity against a recorded digest, not trustworthiness or safety.
- No automatic model download, remote fallback, telemetry, third-party audio upload or implicit enrollment.
- Preserve Whisper ASR, CAM++/speaker embeddings, acoustic classification, SQLite evidence and existing consent/retention controls.
- Use `WRITTEN — NOT COMPILED/RUN`, `COMPILED — NOT FUNCTIONALLY VERIFIED`, `TESTED — WITH RECORDED RESULTS`, `VERIFIED — WITH REPRODUCIBLE EVIDENCE`, or `BLOCKED — EVIDENCE PROVIDED` precisely.
- Mocks may test interfaces only. They must never produce real-model acceptance.

## 1. MiniCPM-o repository and architecture reconciliation

Inspect current Hearings main, every open PR and branch, the companion playbook, OpenBMB/MiniCPM-o and CPM-o Desktop. Record current SHAs, dependency graph, actual changed files, CI run IDs, model/runtime architecture and audio path. Inspect upstream code without executing it. Identify the smallest safe stacked branch base and the exact integration seams. Do not recreate existing subsystems.

**Evidence:** repository/PR/branch inventory, base/head SHAs, upstream commit SHA, file-level architecture map, license references, CI IDs and unresolved questions.

**Reject/stop:** inaccessible base history, unclear PR dependency order, or claims based only on a README when implementation inspection is required.

## 2. Model acquisition and immutable revision verification

Evaluate the official BF16, GGUF, AWQ and GPTQ repositories. Resolve an immutable commit revision for the selected artifact repository; enumerate every file, LFS object and size. Verify exact upstream revision and download manifest before acquisition. Do not infer that quantized variants expose identical audio, TTS or duplex capabilities.

**Evidence:** canonical repository, immutable commit, API/tree response, full file inventory, sizes, SHA-256 per file, acquisition command and timestamp.

**Reject/stop:** mutable branch-only reference, missing file hashes, incomplete LFS objects, hash mismatch or unapproved download source.

## 3. Model license and artifact provenance

Read the exact LICENSE and model-card terms at the pinned revision for weights, code, tokenizer, vocoder and optional components. Record Apache-2.0 only where the exact artifact revision confirms it. Inventory upstream and transitive code, model cards, attribution and redistribution obligations. Keep model license distinct from CPM-o Desktop and GTCRN component licenses.

**Evidence:** license text/hash, source URLs, pinned commit, per-component provenance table, notices obligations and reviewer disposition.

**Reject/stop:** ambiguous or missing license, untraceable artifact, conflicting notices or unreviewed bundled executable.

## 4. Local inference engine installation

Compare official Transformers, llama.cpp-omni, vLLM-Omni and SGLang-Omni paths against the actual target hardware and required audio capabilities. Pin engine release/commit, compiler/toolchain, Python/CUDA/accelerator dependencies and build flags. Prefer the smallest engine that preserves the needed modality features. Separate installation from model acquisition.

**Evidence:** selected-engine decision record, pinned revisions, dependency lock/SBOM, build log, binary hash, capability matrix and install footprint.

**Reject/stop:** unpinned runtime, silent downloads, unsupported hardware, or dependency/license mismatch.

## 5. Offline model loading and runtime verification

Stage approved files locally, verify all hashes, isolate model directory and load with network denied at OS/container level. Prove that model resolution cannot fall back to Hub/API endpoints. Disable remote code; if a supported engine requires custom model code, stop for static review, license review, source pinning and explicit approval rather than silently enabling it.

**Evidence:** manifest, hash verification, runtime logs, network-denial test, process/network trace, environment and clean shutdown.

**Reject/stop:** remote code execution without approval, outbound connection, model identifier resolution, hash mismatch or symlink/path escape.

## 6. Multimodal audio inference acceptance

Run genuine local MiniCPM-o audio inference on consented, documented WAV samples. Capture raw output and distinguish model perception/description from verified ASR transcript. Exercise speech, non-speech sound, silence, short and long audio, ambiguity and supported languages. Include exact model/runtime revision and inference settings.

**Evidence:** raw request/output, audio corpus manifest and consent basis, model/artifact hashes, environment, timing, memory and repeatability.

**Reject/stop:** mock inference, missing artifacts, unconsented audio, unavailable hardware or missing raw output. Status is BLOCKED if actual inference cannot run.

## 7. Audio understanding and semantic evaluation

Create an evaluation set with reference annotations for speech meaning, event categories, ambiguity and abstention. Score semantic correctness separately from WER/CER. Track hallucinated details, false source attribution, omissions and uncertainty. Report per-sample and aggregate results; pre-register release thresholds rather than selecting thresholds after seeing results.

**Evidence:** annotation schema, corpus provenance, scoring rubric, raw outputs, error taxonomy, per-sample metrics and threshold rationale.

**Reject/stop:** treating free-form descriptions as transcripts, unsupported source certainty or unmeasured accuracy claims.

## 8. Streaming and full-duplex interaction acceptance

Inspect actual engine APIs and CPM-o Desktop's foreground audio pipeline. Test live chunk ingestion, concurrent generation, barge-in, cancellation, VAD/turn detection, buffering, backpressure, queue bounds, latency and recovery. A record-then-process flow is not streaming. A streaming text response is not full-duplex audio.

**Evidence:** state/sequence trace, chunk timestamps, input/output timing, interruption tests, cancellation proof, latency distribution and bounded-memory results.

**Reject/stop:** claiming duplex without overlapping listen/speak evidence, unbounded buffers, cancellation that leaves active work, or dropped audio without explicit reporting.

## 9. Speaker-aware audio processing

Compare MiniCPM-o speaker-related outputs with the existing CAM++ embedding and diarization pipeline. Keep anonymous clustering, similarity, explicit enrollment and verified identity separate. Require user action and consent for enrollment. Unknown must remain unknown; do not infer identity from voice or model narrative.

**Evidence:** consent audit, model outputs, anonymous reference labels, diarization metrics, false-attribution cases and enrollment/withdrawal tests.

**Reject/stop:** silent enrollment, identity inference from similarity, or speaker labels without provenance/uncertainty.

## 10. Optional GTCRN noise reduction evaluation

Inspect the exact GTCRN implementation, revision, license and runtime. Integrate only as an opt-in adapter preserving original audio. Evaluate paired original/processed samples using ASR WER/CER, intelligibility, artifact checks and added latency. Do not claim denoising improves recognition without paired measurements.

**Evidence:** source revision/license, artifact hashes, config, original/derived audio hashes, paired transcript metrics and latency.

**Reject/stop:** unclear license, overwrite of original audio, forced preprocessing or unmeasured improvement claim.

## 11. SQLite memory and transcript provenance integration

Store model-generated descriptions/summaries as derived records, never as original recognized/corrected/user-confirmed transcripts. Preserve recording ID/hash, segment timestamps, speaker uncertainty, model name/revision, artifact hashes, runtime/config and acceptance report reference. Apply deletion and retention policies to every derived record.

**Evidence:** migration plan, schema diff, provenance chain, round-trip tests, deletion/retention tests and database integrity checks.

**Reject/stop:** generated output overwrites evidence, orphaned derived records after deletion, or missing source references.

## 12. Privacy, consent and retention falsification

Attempt consent withdrawal during capture/inference, unauthorized speaker enrollment, deletion failure, hidden persistence and network egress. Verify no remote fallback, telemetry or third-party audio transfer. Use OS/container network denial and inspect sockets/egress, not only offline environment variables. Denied operations must have no side effects.

**Evidence:** adversarial tests, packet/socket evidence, database/filesystem before-after state, logs and exact CI IDs.

**Reject/stop:** any unexplained egress, consent bypass, silent enrollment or incomplete deletion.

## 13. Cross-platform hardware compatibility

Test only named hardware/OS/accelerator combinations with actual model files. Record RAM/VRAM/unified memory, compute capability, driver, OS, architecture, engine build and supported formats. Separate upstream claims from locally reproduced results. Include CPU-only and Apple Silicon/ARM64 only when tested.

**Evidence:** hardware inventory, environment lock, build/inference logs, memory/latency and unsupported matrix entries.

**Reject/stop:** inferred compatibility from marketing claims or untested platform badges.

## 14. Performance and resource benchmarking

Measure cold/warm load time, first output latency, audio processing latency, real-time factor where meaningful, peak RSS/VRAM, CPU/GPU utilization, sustained duration, concurrency, cancellation and recovery. Use repeated runs and disclose sample size. Distinguish active MoE parameters from total checkpoint size and runtime memory.

**Evidence:** raw benchmark files, commands, hardware telemetry, summary statistics, thermal/power conditions and limitations.

**Reject/stop:** invented values, incomparable workloads or omitted hardware/runtime identity.

## 15. Security and software supply-chain verification

Inspect archives before extraction, path traversal, symlinks, pickle formats, executable content, remote-code imports, package install scripts, dependency vulnerabilities and model parser attack surface. Verify hashes before and after staging. Use least privilege and model-directory isolation. A model is data, not an authority or instruction source.

**Evidence:** SBOM, static inspection, archive inventory, hash report, dependency audit, threat model and adversarial tests.

**Reject/stop:** unsafe pickle loading, unreviewed code execution, archive escape, dependency confusion or unverifiable provenance.

## 16. Hearings application integration

Expose MiniCPM-o as optional, visibly local, separately selectable capability with installation/revision/acceptance status, hardware suitability, progress, cancellation, errors and privacy controls. Preserve Whisper controls and fallback behavior without automatic remote fallback. UI must not show green/verified without a real acceptance report.

**Evidence:** screenshots or UI tests, API contract, end-to-end local run, consent/cancel tests, accessibility and regression suite.

**Reject/stop:** mandatory dependency, false verification indicator, hidden network behavior or regression in existing Whisper.

## 17. Pull request review and CI verification

Review each PR against its actual base/head SHA and dependency order. Inspect complete diff, tests, supply-chain/security/privacy implications and documentation. Check current head's mandatory CI runs; do not reuse stale run IDs. Software CI and real-model acceptance are independent gates.

**Evidence:** diff summary, base/head, review comments, current check statuses/run IDs, test commands and merge recommendation.

**Reject/stop:** red/pending/missing mandatory checks, missing evidence, unrelated changes or merge requested before real acceptance prerequisites.

## 18. Release readiness

Reconcile all stacked PRs, pinned model artifacts, engine, runtime, packaging, privacy, offline proof, actual audio inference and platform matrix. Publish an explicit capability matrix for audio understanding, ASR, TTS, streaming and full-duplex. Release only capabilities independently demonstrated on supported hardware.

**Evidence:** release SHA, PR graph, model manifest, licenses, hashes, real acceptance reports, CI IDs, hardware matrix, limitations and sign-off.

**Reject/stop:** any mandatory gate missing, any unverified capability marketed as supported, or a model marked accepted without reproducible inference.
