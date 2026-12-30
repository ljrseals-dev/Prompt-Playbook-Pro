# MiniCPM-o 5.5 — dedicated engineering and acceptance prompts

Version: 1.1.0  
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


## 19. Pinned llama.cpp-omni O5 runtime build and output contract

Inspect the exact immutable runtime commit recorded in the target repository's
model manifest. Do not infer support from the default-branch README. Verify the
actual O5 enum/pipeline, CMake targets, model-path resolution, audio API, output
path, TTS behavior and streaming implementation. Record stale documentation
and absent targets as integration findings.

Build only the pinned source and the minimal adapter target. Do not download
model weights in ordinary CI. Keep source, build configuration and output
wrapper in separate review boundaries. Record compiler, CMake version, build
flags, source commit, submodule commits, binary SHA-256 and build-artifact path.
Verify the source checkout is clean and exactly pinned.

When the upstream CLI does not expose the generated text needed by the
application, prefer a separately reviewed wrapper around the public runtime API
over parsing debug logs or enabling unrelated TTS components. The wrapper must
consume the actual generated text queue, preserve runtime errors, support
timeout/cancellation and return non-empty output only after real inference.
Do not modify upstream source silently.

**Evidence:** exact upstream file paths and commit, CMake target list, build
command/log, binary hashes, source/submodule identity, wrapper interface, raw
model output and a clear WRITTEN — NOT COMPILED/RUN or COMPILED — NOT FUNCTIONALLY
VERIFIED status.

**Reject/stop:** runtime revision drift, missing target, path resolver mismatch,
unreviewed upstream patch, empty/mock output, or claims of streaming/full-duplex
based only on a sequential file test.

## 20. Ten-artifact integrity, licensing and network-denied acceptance

Use the existing immutable model manifest. Verify that exactly ten declared
artifacts are present under the approved local model root. Reject absolute
paths, parent traversal, symlink escape, non-regular files, incorrect sizes,
invalid GGUF magic and SHA-256 mismatch. Record expected and actual size/hash
for each artifact. Do not download missing files automatically.

Treat upstream license declaration and downstream review state separately.
If license review is REVIEW_REQUIRED, do not load or execute the model even if
file hashes match. A hash proves identity against a manifest, not license
permission or safety.

For strict offline acceptance, prove OS-level network denial before loading
the model. An environment variable or the absence of a remote fallback in
application code is not sufficient. On Linux, a network namespace must show
loopback-only interfaces and no default IPv4/IPv6 route; run the inference
process inside a separately created isolated namespace. If isolation cannot
be established, return BLOCKED.

Capture model/runtime revisions, artifact hashes, audio hash and duration,
hardware/RAM/VRAM/disk, quantization, inference time, real-time factor, peak
memory, actual generated output and reproducibility metadata. Keep generated
audio descriptions separate from verified transcripts; compute WER/CER only
when a transcript and valid reference exist. Streaming and full duplex remain
separate gates.

**Evidence:** ten-file verification report, per-file hashes/sizes, license
disposition, offline namespace proof, real inference report, raw output,
hardware/resource data and exact reproduction command.

**Reject/stop:** missing artifacts, REVIEW_REQUIRED license, hash/path failure,
network egress, fake inference, unmeasured hardware compatibility or green
acceptance without a real report.

## Execution 003 findings (not an acceptance result)

- Model revision: 409762fc4236f3ed9b1e32bbcd68522a6ca4817f.
- Runtime revision: 151327f1755f0f63c5dd5e3b7ad1245d160ae09f.
- Ten artifacts total 24,663,487,616 bytes (22.97 GiB).
- The pinned runtime source contains O5 code, while its README describes 4.5;
  the pinned CMake target list has no llama-omni-server.
- Hearings has written a separate C++ wrapper around the O5 API to retrieve
  generated text without enabling TTS.
- The model license remains REVIEW_REQUIRED; local artifacts and actual
  inference are NOT_RUN.
- The current adapter is one-shot audio-only. Streaming/full-duplex, SQLite
  provenance, application UI and full security falsification remain separate
  work packages.
- The Linux reference environment had 5.8 GiB RAM and 30 GiB free disk; it is
  insufficient for real-model acceptance.

These are implementation findings and blockers, not a successful model run.


## Additional runtime build finding — 2026-12-30

The first Linux build exposed a second upstream integration issue after the
CMake target gating was corrected. GCC failed at
OpenBMB/llama.cpp-omni revision 151327f1755f0f63c5dd5e3b7ad1245d160ae09f,
src/llama-model-loader.cpp:517, with a duplicate explicit instantiation of
get_key_or_arr for std::array<unsigned int, 512>. The compiler suggested
-fpermissive. The Hearings integration scopes that compatibility flag to this
single upstream translation unit for GNU C++ only; it does not change upstream
source and does not relax diagnostics for other files. The corrected build
has not yet been run successfully. Preserve WRITTEN — NOT COMPILED/RUN until
a new CI run proves both runtime targets compile and execute their help paths.


## Execution 003 — current CI and CMake findings

- Hearings current main: `46e2812450e48573e3ac6270189b694cc0c72a40`. Its Git tree matches `806618ef8b51da8adacbc2f418c182af9aa6a389`; the later revert commits restored the prior mainline tree after two accidental direct-to-main updates. No intended MiniCPM runtime or app changes remain on main.
- PR #23 is the current runtime/adapter PR; PR #24 is the stacked SQLite/privacy/application PR. Both remain draft.
- Full Python 3.11 and 3.12 suites passed in PR #21 run `52700027761`. The earlier runtime preflight failed because the source compile option was not applied to the upstream source directory.
- The current CMake fix uses `set_source_files_properties(... DIRECTORY "${LLAMA_OMNI_SOURCE_DIR}/src" ...)`, because that is the directory that adds `llama-model-loader.cpp` to the upstream `llama` target. The build script identifies GNU C++ from `CMakeCXXCompiler.cmake` and requires the exact compile command in `compile_commands.json` to contain `-fpermissive`; otherwise it fails before compilation.
- Current PR #23 run `52700233239`: full Python 3.11 and 3.12 suites passed; the pinned runtime build job is still in progress. This is not yet a runtime build success.
- PR #24 run `52700298175`: Python 3.11 full suite passed; Python 3.12 and runtime build were still running at the latest check.
- The manifest remains `REVIEW_REQUIRED`, local model artifacts are absent, and no genuine inference, WER/CER, hardware benchmark or OS network-denial result exists.
- The Linux reference host has 5.8 GiB RAM and 30 GiB free disk, insufficient to establish compatibility with the 22.97 GiB artifact set.
- Apple Cider was not available in the execution surface. GitHub repository/CI operations were used directly; no autonomous agents are claimed.

Keep runtime status `WRITTEN — NOT COMPILED/RUN` until the new source-directory compile-flag preflight passes, both runtime targets build, both CLI help commands execute, and required CI is green. No PR may be merged while the mandatory runtime build is failed, missing or pending.

### Latest verification update

Both current Hearings PRs now have successful full Python 3.11/3.12 test matrices:
- Runtime PR #23: run `52700233239` — Python 3.11 and 3.12 passed; Linux runtime build still running.
- Memory/application PR #24: run `52700298175` — Python 3.11 and 3.12 passed; dependent Linux runtime build still running.

This does not satisfy runtime acceptance. The current GCC workaround uses the explicit upstream `src` CMake directory scope and must still pass the compile-command preflight, compile both binaries, and execute both CLI help checks.


### Runtime build completed — functional acceptance still blocked

The current Hearings runtime PR #23 compiled successfully in Linux CI:
- Run: `52700543439`
- GCC 13.3.0 / CMake 3.31.6 / Ubuntu 24.04 x86_64.
- The exact `src/llama-model-loader.cpp` compile command passed the scoped `-fpermissive` preflight.
- `llama-omni-cli` and `senses-hearing-omni-cli` compiled; both `--help` checks passed.
- No model weights downloaded.
- Artifact ID `18220675766`, 6,776,917 bytes, SHA-256 `e0a0d7e0189fed621ae27073443177d05b6e9933b9de6dff24ee12b969ce1b52`.

The runtime is now `COMPILED — NOT FUNCTIONALLY VERIFIED`. PR #24's full Python 3.11/3.12 suites and runtime build passed in run `52700298175`. PR #25 adds optional anonymous speaker clustering and acoustic classification; its full Python 3.11/3.12 suites and dependent runtime build passed in run `52700981117`. Its runtime artifact is ID `18221060150`, SHA-256 `f887669cfa0626a9aaae806d1de64f1a710ac519f060468ce0e24286457f25ac`.

No model artifacts are present, license review remains `REVIEW_REQUIRED`, and no real MiniCPM-o inference, WER/CER, model memory/latency benchmark or OS network-denial result exists. The build emitted an upstream infinite-recursion warning in the unused TTS `token2wav-impl.cpp` path; TTS is disabled in the Hearings wrapper and was not exercised. The pinned README/help examples still contain 4.5 filenames despite the O5 mode in the source; review remains required.


### 21. Pinned real-audio corpus and benchmark

Use the Hearings corpus work package as the acceptance authority:
- Pin dataset repository and immutable revision; pin metadata repository commit separately.
- Preserve per-file source, license, attribution, modifications, reference transcript, speaker turns, language and duration.
- Acquire audio only with an explicit command. Ordinary CI must not download model weights or corpus audio.
- Record actual byte size and SHA-256 at acquisition; verify those records in strict offline mode.
- Keep original audio immutable. Synthetic noise/music/silence/environmental augmentations must be labeled synthetic and record seed, source audio, SNR and generation settings.
- Compare Faster-Whisper to reference transcripts using WER/CER only when a valid transcript reference exists.
- Treat MiniCPM-o audio descriptions as descriptions, never transcripts; never calculate WER/CER against them.
- Preserve raw outputs, model/runtime revisions, artifact hashes, hardware, inference duration, RTF and memory.
- Speaker DER is approximate unless a standards-compliant overlap-aware scorer and collar policy are used.
- Missing corpus/model artifacts or blocked network acquisition must produce BLOCKED, never a passing acceptance result.
- Natural environmental/music/noise samples require per-file license and attribution review; do not treat synthetic rain/noise/music as real-world recordings.


### 22. Strict offline execution and security falsification

Do not treat an offline environment variable or a successful child namespace probe as proof that inference itself was isolated. Require the actual acceptance/app process to run inside a network-denied namespace:
- Linux reference: `scripts/run_network_denied.sh -- <command>`.
- Verify the current process has loopback-only interfaces, no default IPv4/IPv6 routes, and failed external TCP/DNS probes.
- Fail closed when `unshare` is unavailable or namespace creation is denied. Do not label another OS offline-verified until its provider is implemented and independently tested.
- Require `acceptance.py --offline` to verify the current process; a missing proof is BLOCKED, not PASSED.
- Serialize MiniCPM inference when the runtime is not proven safe for concurrent execution.
- Test transactional deletion rollback, corrupted database handling, cancellation, consent withdrawal, malformed inputs, unsafe artifacts, resource limits and no-side-effect denials.
- Keep real-model security falsification separate from unit-level tests. No passing release status without a model-loaded test run and preserved evidence.
