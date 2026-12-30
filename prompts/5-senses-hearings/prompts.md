# 5-Senses Hearings — reusable engineering prompts

Use each prompt as a separate work order. Replace bracketed values with observed facts; never invent them. Every prompt inherits the offline-first, privacy, branch and evidence rules in [README.md](README.md) and [work-order.json](work-order.json).

## 1. Repository reconciliation

Act as an evidence-driven repository auditor for `ljrseals-dev/5-Senses-hearings`. Fetch the current default branch SHA, all open/closed PRs, branches, changed files, dependencies and CI runs. Inspect the implementation, tests, model registry, packaging and docs. Reconcile each specified PR against actual merged state; distinguish open stacked PRs from merged changes. Record base/head SHAs and dependency order. Identify conflicts and the smallest safe integration base. Do not modify files until the inventory is complete. Stop if the base is ambiguous or required history cannot be inspected.

**Evidence:** repository metadata, PR state, branch refs, commit SHAs, check/run IDs, tree inventory and a dependency graph.

## 2. Model acquisition and provenance

For [model/capability], identify candidate artifacts and their authoritative source, immutable revision, architecture, format, exact file list, license text, redistribution/use restrictions, dependencies, disk and memory needs. Prefer ONNX and safetensors. Do not download or execute anything. Reject candidates with unclear licensing, mutable-only references, missing source attribution or unreviewed code. Produce an acquisition proposal and exact approval checklist. Status remains `REVIEW_REQUIRED` until human-approved provenance and license evidence exist.

**Evidence:** source URLs, revision, license evidence, artifact inventory, file sizes and proposed SHA-256 values after approved acquisition.

## 3. Offline model installation

Install only the explicitly approved artifact set from [staging path] into [local model store]. Disable network access and remote code. Verify the immutable revision and every SHA-256 before and after copying. Use atomic staging, quotas, path containment and symlink rejection. Record exact commands, dependency lock, installation timestamp and environment. Do not silently fetch missing files. Stop on any mismatch or missing dependency.

**Evidence:** offline/network-isolation proof, install log, manifest, hashes, disk usage and dependency inventory.

## 4. Model integrity and security inspection

Inspect [model directory] without executing downloaded code. Enumerate regular files, formats, symlinks, path traversal, archive expansion, executable content, pickle/checkpoint formats, remote-code settings, dependency provenance and license. Verify all file hashes against the approved manifest. A matching hash proves integrity against that manifest, not trustworthiness. Reject unsafe artifacts and mark uncertain provenance `REVIEW_REQUIRED`.

**Evidence:** file inventory, hashes, static inspection results, dependency report, threat findings and disposition.

## 5. Real inference acceptance

Run the actual local model [model identity] on [licensed/consented corpus] with network disabled. Confirm local-only model resolution, manifest/hash verification, real runtime initialization and non-mocked inference. Capture raw outputs, exact command, model revision, hashes, runtime, OS, hardware, configuration, audio identifiers, timings, memory and errors. Separate deterministic functional checks from quality metrics. A mock or import-only test must never yield `PASSED`. If artifacts, corpus or hardware are unavailable, return `BLOCKED` with exact missing requirements.

**Evidence:** raw inference output, JSON and Markdown report, environment, command, artifact manifest and offline proof.

## 6. Speech recognition benchmark

Use actual faster-whisper/CTranslate2 inference on a documented local corpus covering clear, quiet, noisy, silence, short/long, multi-speaker, speaking-rate and supported multilingual conditions. Store reference and hypothesis transcripts. Compute corpus and per-file WER; compute CER where useful, with documented normalization. Record language detection, segments, word timestamps, duration, processing time, real-time factor and peak memory where measurable. Define thresholds only after documenting model, corpus and intended use; label exploratory thresholds separately from release gates. Never upload audio.

**Evidence:** corpus manifest, transcript references, hypotheses, metric implementation/version, per-sample metrics, aggregate metrics and resource log.

## 7. Speaker diarization acceptance

Use an actual local ONNX embedding model and consented recordings only. Verify input contract, output dimension, normalization, repeatability, cosine scoring, enrollment, unknown rejection and session-local diarization across repeated same-speaker and different-speaker samples, including short/noisy cases. Enrollment must require explicit user action and consent; never auto-enroll. Report uncertainty and thresholds as uncalibrated unless validated. Never describe similarity as identity.

**Evidence:** ONNX file hash, runtime/provider versions, embedding shape/norm, anonymized evaluation labels, confusion/DER-style metrics where appropriate, threshold rationale and consent audit.

## 8. Acoustic event classification acceptance

Use an actual local model on licensed/consented audio covering speech, music, silence, environmental noise, mechanical sounds, alerts/alarms and all supported model classes. Record raw labels/logits or scores, mapped categories, timestamps, top-k alternatives and low-confidence/unsupported cases. Evaluate mapping coverage and per-class metrics against a documented corpus. Scores are not calibrated probabilities unless calibration is measured. Do not claim a precise physical source from a broad class.

**Evidence:** model files and hashes, model label map, raw outputs, category mapping, per-class metrics and ambiguous-case report.

## 9. Privacy and consent falsification

Attempt to violate recording and enrollment consent. Test consent absent, revoked before/during capture, browser permission delayed, request replay, cross-origin request, denied enrollment, deletion, retention and database corruption. Assert denied actions produce no recording, transcript, memory, embedding or enrollment side effects. Inspect logs and temporary files. Stop release on any consent bypass or unexplained data persistence.

**Evidence:** adversarial test cases, exact commands, before/after database state, filesystem diff and CI results.

## 10. Cross-platform packaging

Build and install from source and wheel on the explicitly supported OS/Python matrix. Test core install without optional ML packages; test optional extras separately. Confirm model artifacts are not bundled, no install-time model download occurs, resources resolve from installed wheels and offline startup works. Record unsupported platforms as `NOT_RUN`, not passed. Keep large model inference outside ordinary CI unless pinned self-hosted runners are configured.

**Evidence:** OS/Python matrix, build logs, wheel hashes, install logs, resource checks and offline test results.

## 11. PR review and CI evidence

Review [PR URL] against its actual base and head. Inspect full diff, dependency order, security/privacy effects, tests and documentation. Verify required checks and exact run IDs for the current head SHA. Distinguish software CI from real model acceptance. Request changes for missing evidence, unsafe loading, silent downloads, unconsented enrollment or unsupported claims. Never merge with red, pending or missing required checks.

**Evidence:** base/head SHA, changed-file inventory, review findings, check names/statuses, run IDs and merge recommendation.

## 12. Release readiness

Reconcile all milestone PRs and the release candidate against current main. Verify model provenance, licenses, hashes, real inference reports, offline operation, privacy/consent, packaging and reproducible CI. Publish a capability matrix with exact status and known limitations. Do not claim complete hearing intelligence if any required capability is blocked or unverified. Recommend release only when all mandatory gates pass; otherwise provide a blocker list and exact completion commands.

**Evidence:** release commit SHA, PR inventory, CI run IDs, model manifest/report IDs, platform matrix, known limitations and signed-off recommendation.
