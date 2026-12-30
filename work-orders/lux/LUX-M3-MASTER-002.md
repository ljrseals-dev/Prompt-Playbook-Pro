# LUX M3 — Final Autonomous Engineering Master Work Order

**Work order:** `PPP-LUX-M3-FINAL-ENGINEERING-002`  
**Prompt repository:** `ljrseals-dev/Prompt-Playbook-Pro`  
**Application repository:** `ljrseals-dev/Lux`  
**Orchestrator:** Apple Cider  
**Ground truth:** GitHub  
**Previous application PR:** [Lux PR #3](https://github.com/ljrseals-dev/Lux/pull/3) — MERGED  
**Current Lux main baseline:** `82380c7d89f283fb1ee7222debc61ea59e07f8bb`  
**New Lux integration branch:** `lux/m3-lighting-intelligence-completion`

## Mission

Complete Lux as a lightweight, dependency-light, offline-capable Python cinematography lighting intelligence application. This is continuation work, not a rewrite. Preserve M1/M2 and the merged M3 colorimetry implementation. Build working, integrated features; do not return another proposal as the final deliverable.

The completed application must integrate:
1. Scientific colorimetry and spectral integration.
2. Measured spectral gel transmission, including stacked profiles.
3. Fixture records, provenance, uncertainty, comparison and spectral matching.
4. Temporal flicker analysis with sampling and aliasing limits.
5. Camera/frame-rate/shutter assessment with explicit uncertainty.
6. Integrated lighting analysis and evidence-graded recommendations.
7. A usable offline CLI and deterministic JSON reports.
8. Tests, benchmarks, documentation and independent falsification.

## Ground-truth reconciliation

PR #3 is already merged. Do not reopen, rewrite, or force-update its branch. Its merge commit is `82380c7d89f283fb1ee7222debc61ea59e07f8bb`, with parents `0c93833e94fe37dd195b9059bc32b83df23ad097` and `c1abc26ebb08b38cbaabe237fe519d85b4c09093`.

The merged commit's push CI run is #39 / `52740510695`: SUCCESS on Python 3.8, 3.12 and 3.13. This verifies the merged source snapshot's existing test suite only; it does not establish completion of the broader lighting-intelligence scope.

Start from current `main`, fetch its actual SHA at execution time, and verify that the branch `lux/m3-lighting-intelligence-completion` is based on that SHA. If main has advanced, stop and reconcile rather than assuming this work order's recorded baseline remains current.

## Non-negotiable rules

- GitHub main is authoritative.
- Preserve all functioning M1/M2/M3 behavior and public APIs.
- Inspect before modifying; no blind replacement or duplicate implementations.
- Never force-push, automatically merge, or publish a release/tag.
- No unverified scientific, compatibility, performance or manufacturer claims.
- Keep core dependencies minimal and offline operation possible.
- Python 3.8 is the minimum reference unless repository evidence changes that contract.
- Never fabricate measurements, fixture specifications, gel curves, provenance or test results.
- Missing measurements remain unknown; unverified user input is not manufacturer-verified data.
- A hash establishes byte identity, not scientific authority or truth.
- Every feature must be connected to the application and exercised by tests/CLI.
- If one task is blocked, continue independent tasks and report the blocker.

## Existing application baseline

The merged Lux tree currently contains:
- `lux/color.py`: Wyman–Sloan–Shirley analytic CMF approximation, Planckian SPD, XYZ, xy/u'v', CIE 1960 UCS, CCT/Duv and proprietary visible-spectrum similarity.
- `lux/data.py`: bounded CSV/JSON loading, identical-grid spectral mixing, metadata-only fixture JSON validation.
- `lux/engine.py`: existing analysis/advice and approximate mired CTO/CTB guidance.
- `lux/flicker.py`: percent flicker, flicker index, a DFT dominant-frequency estimate and heuristic shutter indicator.
- `lux/validate.py`: shared scalar/spectrum contracts.
- `lux/__main__.py`: existing CLI.
- Existing tests and M1/M2 regression contracts.

The current tree does not contain dedicated measured-gel, fixture-intelligence, camera-assessment, integrated-analysis or recommendation modules. Confirm this against the live tree before implementation; do not duplicate a file if main has changed.

## Implementation requirements

### A. Scientific colorimetry and spectral integrity
Preserve the existing analytic CMF method and explicitly label it an approximation. Do not claim official CIE table conformance. Obtain or identify an authoritative CIE 1931 2-degree reference dataset only after confirming source, edition/version, license/permission, wavelength range, interval and SHA-256. Never silently download or embed it. Extend the existing comparison utility to record interpolation and maximum absolute errors without implying authority from a hash alone.

Test irregular/sparse sampling, duplicate wavelengths, missing values, non-finite inputs, negative power, zero energy, weak spectra, underflow, overflow, normalization, scale invariance, XYZ, xy, CIE 1960 UCS, u'v', Planckian locus, CCT boundary values and signed Duv above/below the locus. Document interpolation assumptions and unsupported chromaticities. Preserve the proprietary similarity score and never call it CRI, TLCI or TM-30.

### B. Measured gel transmission — priority
Implement `lux/gel.py` and `tests/test_gel.py` if absent; otherwise extend the existing canonical implementation. Support CSV import, wavelength/transmission validation, transmission in [0,1], documented interpolation, no extrapolation, source-SPD coverage validation, filtered SPD, XYZ/chromaticity/CCT/Duv where meaningful, before/after comparison, stacked profiles and deterministic correction reports.

Core relationship: `corrected_spd(λ) = source_spd(λ) × gel_transmission(λ)`.

A measured curve must carry provenance and measurement metadata. Synthetic profiles must be unmistakably synthetic. Do not invent Rosco, Lee Filters or any manufacturer specifications. Reject inadequate/incompatible wavelength coverage. Never silently replace the existing Kelvin-to-mired approximation with a claim of measured transmission.

### C. Fixture intelligence
Implement/extend `lux/fixtures.py` and tests. Support manufacturer/model/category/source type, spectral measurements, CCT, Duv, illuminance, measurement conditions, source provenance, verification date, uncertainty and operating limitations. Provide strict JSON import/export, validation, comparison, spectral matching and target-CCT comparison. Distinguish user-entered, measured, manufacturer-published and independently verified fields. Unknown fields remain unknown.

### D. Flicker and camera intelligence
Preserve/extend `lux/flicker.py`; add `lux/camera.py` and tests. Implement waveform validation, percent flicker, flicker index, frequency estimation, sampling adequacy, aliasing warnings, record-duration assessment, frame-rate/shutter comparisons, exposure-cycle estimates and rolling-shutter risk indicators. Require adequate sampling and duration before frequency claims. Camera compatibility is an estimate, not certification; sensor readout information must not be invented.

### E. Integrated lighting intelligence
Implement/extend `lux/analysis.py`, `lux/lighting.py`, and `lux/recommendations.py` only where a distinct responsibility is justified. Integrate actual colorimetry, gel, fixture, flicker and camera functions. Support key/fill and multiple-fixture comparison, CCT/Duv differences, spectral similarity, relative illuminance, flicker risk, target CCT, mired estimates, measured gel results and camera-aware assessment.

Every recommendation must carry basis `MEASURED`, `CALCULATED`, `HEURISTIC` or `UNKNOWN`, plus explanation, evidence, confidence, limitations, missing measurements and operating conditions. Do not turn unknowns into confident advice. Do not duplicate scientific calculations in the recommendation layer.

### F. CLI and reports
Preserve existing commands and compatibility. Add usable workflows for spectrum, CCT/Duv, chromaticity, fixture comparison, measured gel, flicker, camera assessment, lighting recommendations and deterministic JSON reports. All commands must call actual application functions. Provide useful errors, nonzero failure codes, offline operation and executable examples. No placeholder commands.

### G. Performance and compatibility
Benchmark the M2/M3 baseline and completed application using identical hardware, Python, data and procedures. Measure import time, CMF, XYZ, CCT/Duv, full analysis, gel, flicker, repeated analysis and memory where practical. Report repetitions, sample count, median and environment. No invented speedup claims.

Run the full suite on Python 3.8, 3.12 and 3.13. Keep existing regression tests, including the huge finite spectral input fail-closed contract. Add unit, numerical reference, integration, CLI, file-format and error-path tests. Do not weaken assertions.

### H. Independent falsification
A non-implementing reviewer must attempt to disprove CMF accuracy, XYZ integration, CCT, Duv sign, Planckian refinement, gel transmission, stacked gels, fixture comparisons, flicker, aliasing, camera assumptions, similarity score, recommendations, performance claims and API compatibility. Require reproducible inputs, independent expected values, actual values, error, severity and retest. No self-approval or manufactured approval.

## Agent organization

Apple Cider coordinates specialist work orders and evidence. Use the responsibilities in `LUX-M3-AGENT-ASSIGNMENTS-002.md`. The integration conductor must not be the sole approver of its own scientific work. If Apple Cider is unavailable, report that limitation and use the approved fallback workflow; do not claim Apple Cider executed work it did not execute.

## Work-order sequence

Use the detailed work-order identifiers and dependencies in `LUX-M3-ACCEPTANCE-002.md`. Parallelize only independent tasks. Integrate through the dedicated Lux branch and focused, reviewable commits. The next application PR must be a new PR based on current main; PR #3 is merged and is historical evidence.

## Documentation

Update README, API, user guide, limitations, science methods/reference data and evidence docs. Provide executable examples for daylight/tungsten matching, measured gel, two-LED comparison, flicker investigation, target camera evaluation and a complete cinematography lighting report. Documentation must match actual behavior.

## Required evidence statuses

Use only:
- `VERIFIED`
- `IMPLEMENTED — NOT VERIFIED`
- `NOT RUN`
- `BLOCKED`
- `INSUFFICIENT EVIDENCE`
- `FAILED`

Every status must be supported by a source SHA, command/output, CI run, artifact or reviewer record. Do not call an item complete because a document exists.

## Final report

Return initial/current main SHA; M2 baseline evidence; PR #3 merge SHA; new branch/base/head; files created/modified; actual implemented behavior; numerical methods; reference dataset provenance; exact test commands/results; Python versions; CI run IDs/results; benchmark data; independent falsification findings; API compatibility; limitations; blockers; new PR URL/status; and every acceptance gate. Keep the PR open and do not merge or release without human approval.

## Final directive

Build the integrated application. Do not stop at colorimetry, gel recommendations, fixture metadata, flicker calculations or CLI scaffolding. Prioritize scientific correctness and honest uncertainty. Return working software, executable tests, reviewable commits, CI evidence and independent falsification—not another proposal.

---

## Post-merge status addendum — 2026-12-30

Lux PR #4 has now been merged as `6f604b3a0b08bff8602279cd6904e733f716e49d`. Its measured gel, fixture, flicker, camera, integrated lighting recommendation and CLI implementation passed merge CI run #102 / `52744844836`: 91 tests on Python 3.8, 3.12 and 3.13.

The next work must start from the live current `main`, not the already-merged continuation branch. Remaining acceptance gates are authoritative CIE reference comparison, independent scientific falsification, reproducible performance/memory benchmarks and broader measured-data validation. See `LUX-M3-POSTMERGE-STATUS-003.md`.

Apple Cider remains the designated orchestrator, but no Apple Cider execution is claimed for the direct GitHub work recorded here.


## Prompt-Playbook-Pro companion update

Prompt-Playbook-Pro main now includes PR #5 at `e0388e76d33d42bb840e16c0422292766800d3f1`. This work-order PR remains documentation-only; it does not modify the Lux application repository. Re-run documentation QA on the current PR merge ref before integration.
