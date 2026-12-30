# LUX M3 — Post-Merge Execution Status

**Updated:** 2026-12-30  
**Parent work order:** `PPP-LUX-M3-FINAL-ENGINEERING-002`

## Confirmed repository state

- Lux PR #3 merged: `82380c7d89f283fb1ee7222debc61ea59e07f8bb`.
- Lux PR #4 merged: `6f604b3a0b08bff8602279cd6904e733f716e49d`.
- Current Lux main at this update: `6f604b3a0b08bff8602279cd6904e733f716e49d`.
- PR #4 implementation head: `d20bfa84e2b75ccad6c8f9fa1e351e4b7aaa3d02`.
- PR #4 merge CI run #102 / `52744844836`: SUCCESS, 91 tests on Python 3.8, 3.12 and 3.13.

## Integrated capabilities merged by PR #4

- Measured gel CSV transmission with bounded piecewise-linear interpolation, no extrapolation and multiplicative stacking.
- Provenance-aware fixture records and JSON comparison.
- Flicker sampling adequacy, Nyquist and declared-band aliasing warnings.
- Camera frame-rate/shutter timing estimates with rolling-shutter limitations.
- Fixture analysis, integrated key/fill comparison and evidence-graded recommendations.
- CLI workflows for measured gel, fixture comparison, camera assessment and integrated lighting reports.

## Remaining acceptance gates

- Authoritative CIE 1931 2-degree dataset source, edition, licensing and reproducible ordinate comparison.
- Independent scientific falsification by a non-implementing reviewer.
- Reproducible M2/M3 performance and memory benchmarks.
- Broader measured real-world fixture/gel/camera validation.
- Human acceptance of the remaining scientific gates.

## Execution attribution

The implementation commits and GitHub operations in this work session were performed directly. Apple Cider orchestration was not invoked from this execution environment and must not be credited with these actions. The work order continues to designate Apple Cider as the intended orchestrator for future autonomous execution when available.


## Performance and reference-data update — 2026-12-30

- Lux PR #6 was merged by `ljrseals-dev` as `f106aa4f564d843c91e5f28b442f45e6d5e0f554`.
- Lux PR #7 is open as a draft evidence-only follow-up: https://github.com/ljrseals-dev/Lux/pull/7.
- Benchmark workflow run #17 / `52747278291` compared M2 commit `148b2ec9b13b313766d4d11fcf7466f0a64eb91e` with candidate commit `d6f366b5c9d306df6c5e1ec79d1176bb537a4249` on the same Ubuntu 22.04.5 / Python 3.12.16 runner.
- Two benchmark runs (#17 and #18) are recorded. Import and XYZ integration are consistently faster; repeated CCT/Duv is near parity to faster. Unique-spectrum CCT/full analysis and CMF evaluation remain slower than M2; no overall speedup claim is made.
- CI run #140 / `52747314505`: 100 tests passed on Python 3.8, 3.12 and 3.13.
- After PR #5/#6 merges, main CI run #146 / `52747582108`: 100 tests passed on Python 3.8, 3.12 and 3.13.
- Official CIE 1931 2-degree dataset identified: DOI `10.25039/CIE.DS.xvudnb9b`, CIE 018:2019 Table 6, 360–830 nm at 1 nm, CC BY-SA 4.0, publisher-declared SHA-256 `fa663e3535a7e0763a745993a1f0a192eb0275ac46ad2d1befd7626841e713c1`.
- A user-invoked fetcher verifies publisher metadata and checksums; no dataset was downloaded or bundled in this execution.
- Independent falsification remains NOT RUN. Human acceptance of the remaining scientific gates remains outstanding.


## Evidence-only follow-up verification — 2026-12-30

- Lux PR #7 is open as a draft: https://github.com/ljrseals-dev/Lux/pull/7.
- Exact PR-head CI run #153 / `52747801023`: SUCCESS, 100 tests on Python 3.8, 3.12 and 3.13.
- Benchmark workflow run #21 / `52747801070`: SUCCESS; artifact #`18240070854`, SHA-256 `b1972f9e6cab2cf3f0f4ddae950a92274677e8d57f92cbc5fd52719cdc32c0bf`.
- PR #7 changes evidence/documentation only; application source is unchanged.
