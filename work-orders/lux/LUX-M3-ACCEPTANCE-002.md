# LUX M3 — Work Orders and Acceptance Gates

**Parent:** `PPP-LUX-M3-FINAL-ENGINEERING-002`

## Work-order sequence

| ID | Work | Depends on | Completion evidence |
|---|---|---|---|
| `LUX-M3-REC-001` | Reconcile current main, PR #3 merge and current tests | None | Base SHA, inventory JSON, baseline test/CI evidence |
| `LUX-M3-SCI-002` | CMF provenance, XYZ, chromaticity, Planckian/CCT/Duv validation | REC-001 | Independent numerical comparisons and boundary tests |
| `LUX-M3-SPD-003` | Spectral edge cases/interpolation contracts | REC-001 | Tests for irregular, sparse, duplicate, missing, weak and extreme inputs |
| `LUX-M3-GEL-004` | Measured gel engine and stacked transmission | SPD-003, SCI-002 interfaces | CSV fixtures, measured/synthetic provenance, coverage and correction tests |
| `LUX-M3-FIX-005` | Fixture intelligence and uncertainty/provenance | SPD-003 | JSON round trips, validation and comparison tests |
| `LUX-M3-FLK-006` | Flicker measurement and sampling adequacy | REC-001 | Known waveform/frequency tests and aliasing counterexamples |
| `LUX-M3-CAM-007` | Camera timing and compatibility assessment | FLK-006 | Frame-rate/shutter cases with limitations and unknown readout handling |
| `LUX-M3-LGT-008` | Integrated lighting and recommendations | SCI, GEL, FIX, CAM | End-to-end measured/calculated/heuristic/unknown evidence tests |
| `LUX-M3-CLI-009` | CLI and deterministic reports | GEL, FIX, LGT | Subprocess tests, JSON schema, error exit tests, offline run |
| `LUX-M3-BEN-010` | M2/M3 benchmark suite | REC-001, integration candidate | Reproducible raw data, median, repetitions, environment |
| `LUX-M3-FAL-011` | Independent falsification | Feature freeze | Independent reviewer report and resolved findings |
| `LUX-M3-INT-012` | Final integration and PR acceptance | All feasible prior work | Full matrix, review, evidence report, human acceptance |

## Acceptance gates

- [ ] Current main SHA fetched at execution time; PR #3 confirmed merged.
- [ ] Existing M1/M2 contracts preserved, including huge-finite-spectrum fail-closed behavior.
- [ ] CMF approximation accurately identified; authoritative reference provenance/license recorded or explicitly blocked.
- [ ] XYZ, xy, UCS, u'v', normalization and zero-energy cases tested.
- [ ] CCT test points: 1000, 2000, 2856, 3200, 4200, 5600, 6500, 10000, 12200, 20000 K.
- [ ] Duv sign independently checked above and below the locus.
- [ ] Spectral integration edge cases pass without invented missing data.
- [ ] Measured gel CSV, interpolation, no extrapolation, stacked profiles and correction reports work.
- [ ] Fixture profiles preserve provenance, uncertainty and unknown fields.
- [ ] Flicker sampling adequacy, frequency and aliasing limits enforced.
- [ ] Camera assessment distinguishes measured from estimated compatibility.
- [ ] Recommendations carry evidence basis, confidence, limitations and missing data.
- [ ] CLI exercises real application functions and emits deterministic JSON.
- [ ] Offline operation verified.
- [ ] Python 3.8, 3.12 and 3.13 full suite passes.
- [ ] Benchmarks include reproducible procedure and median timings.
- [ ] Independent falsification completed; findings resolved or documented.
- [ ] Documentation and examples execute against current code.
- [ ] New PR is open, reviewable and not merged.
- [ ] Human acceptance obtained before merge/release.

A gate without direct evidence remains open. Blocked reference data does not stop independently achievable implementation, but prevents any claim of authoritative conformance.