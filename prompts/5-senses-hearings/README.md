# 5-Senses Hearings model acceptance playbook

**Playbook ID:** `5SH-MODEL-ACCEPTANCE`  
**Version:** `1.0.0`  
**Companion repository:** [ljrseals-dev/5-Senses-hearings](https://github.com/ljrseals-dev/5-Senses-hearings)  
**Runtime dependency:** None. Copy or adapt these prompts; the hearing application must not import Prompt-Playbook-Pro.

## Purpose

A reusable prompt pack for evidence-driven, offline-first model engineering. It supplements the Prompt Playbook Pro Eval Suite, Changelog, Hygiene Checklist, 5-Question Diagnostic and Patch Audit. It does not claim that a prompt, adapter import, mock, or passing unit test proves model capability.

## Machine-readable work-order metadata

See [work-order.json](work-order.json). Each execution should copy the metadata into its work-order record and fill the repository, base/head SHA, model identity, evidence paths and status fields. Do not overwrite prior evidence.

## Prompt catalog

1. [Repository reconciliation](prompts.md#1-repository-reconciliation)
2. [Model acquisition and provenance](prompts.md#2-model-acquisition-and-provenance)
3. [Offline model installation](prompts.md#3-offline-model-installation)
4. [Model integrity and security inspection](prompts.md#4-model-integrity-and-security-inspection)
5. [Real inference acceptance](prompts.md#5-real-inference-acceptance)
6. [Speech recognition benchmark](prompts.md#6-speech-recognition-benchmark)
7. [Speaker diarization acceptance](prompts.md#7-speaker-diarization-acceptance)
8. [Acoustic event classification acceptance](prompts.md#8-acoustic-event-classification-acceptance)
9. [Privacy and consent falsification](prompts.md#9-privacy-and-consent-falsification)
10. [Cross-platform packaging](prompts.md#10-cross-platform-packaging)
11. [PR review and CI evidence](prompts.md#11-pr-review-and-ci-evidence)
12. [Release readiness](prompts.md#12-release-readiness)

## Execution protocol

- Ground truth is the current target repository default branch SHA, freshly read at execution time.
- Reconcile existing PRs and dependencies before branching. Do not assume PRs are merged.
- Use a new branch; never force-push, overwrite main, or merge with failed/missing required checks.
- Separate software tests, mocked adapter tests and real model inference.
- Every real model result must identify exact artifact hashes, immutable revision, license, runtime, environment, audio corpus and command.
- Model files and audio are local-only during acceptance. No implicit downloads, telemetry or third-party inference.
- Keep source audio and speaker embeddings out of Git unless they are explicitly approved, appropriately licensed, non-sensitive test assets.
- Report uncertainty. Similarity is not identity; classification is not proof of a physical source.
- Stop on missing provenance, unclear licensing, unsafe artifacts, hash mismatch, unexpected network access, consent failure or insufficient evidence.

## Status vocabulary

Use only: `NOT_RUN`, `BLOCKED`, `FAILED`, `PASSED`, `PASSED_WITH_LIMITATIONS`, `REVIEW_REQUIRED`.

Repository engineering reports must additionally distinguish:
- `WRITTEN — NOT COMPILED/RUN`
- `COMPILED — NOT FUNCTIONALLY VERIFIED`
- `TESTED — WITH RECORDED RESULTS`
- `VERIFIED — WITH REPRODUCIBLE EVIDENCE`
- `BLOCKED — EVIDENCE PROVIDED`

## Integration boundary

The hearing repository may link to this playbook and vendor a reviewed, version-pinned copy of prompt text if desired. It must not add a runtime package, network call, API credential, or build-time requirement on Prompt-Playbook-Pro.
