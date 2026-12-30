# LUX M3 — Independent Scientific Falsification Protocol

**Parent:** `PPP-LUX-M3-FINAL-ENGINEERING-002`  
**Reviewer:** Agent 08 or a separately identified human reviewer who did not implement the reviewed feature.

## Required attacks

1. CMF: compare analytic approximation ordinates against a traceable permitted reference at every supplied wavelength; inspect range, interpolation and maximum absolute error.
2. XYZ: independently integrate hand-constructed and reference spectra; test irregular spacing, narrow peaks, missing coverage, duplicate wavelengths, underflow and overflow.
3. Chromaticity: verify xy, CIE 1960 UCS and CIE 1976 u'v' transformations independently.
4. CCT: test blackbody round trips and off-locus sources; challenge nearest-point refinement, endpoints and out-of-domain behavior.
5. Duv: construct perturbations on both sides of the locus in CIE 1960 UCS and verify sign convention and perpendicular distance.
6. Gel: independently calculate source × transmission at shared wavelengths; challenge interpolation, endpoints, stacked profiles and no-extrapolation rules.
7. Fixtures: inject contradictory, incomplete, unverified and uncertainty-bearing records; verify no provenance escalation.
8. Flicker: test DC, sinusoidal, square, multi-tone, aliased, undersampled and too-short waveforms with known sample rates.
9. Camera: challenge frame-rate/shutter estimates with missing sensor readout and non-integer cycles; reject certification language.
10. Similarity: independently inspect band boundaries, normalization region and score semantics; ensure no CRI/TLCI/TM-30 equivalence claim.
11. Recommendations: remove or corrupt each measurement and confirm confidence decreases or basis becomes UNKNOWN.
12. Performance/API: reproduce benchmarks and compare public signatures/contracts to the pre-change baseline.

## Finding format

Each finding must contain:
- Unique finding ID and severity.
- Feature and source commit SHA.
- Exact input or minimal reproducer.
- Independent expected result and its derivation/source.
- Actual result.
- Numerical error or behavioral discrepancy.
- Impact and false-confidence risk.
- Proposed disposition.
- Retest commit and result.

## Reviewer independence

The reviewer must not have authored the relevant implementation. Agreement with the implementation's own tests is not sufficient. Synthetic tests establish behavior under synthetic assumptions, not external measurement truth. No approval may be inferred from silence or an unreviewed checklist.