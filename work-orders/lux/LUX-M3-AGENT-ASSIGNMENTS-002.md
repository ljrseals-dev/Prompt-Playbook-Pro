# LUX M3 — Agent Assignments

**Parent:** `PPP-LUX-M3-FINAL-ENGINEERING-002`

| Agent | Role | Owned scope | Required independent evidence |
|---|---|---|---|
| 00 | Integration conductor | Reconciliation, dependencies, branch/PR integration, CI, evidence ledger | Base/head SHAs, commit graph, exact CI runs |
| 01 | Scientific colorimetry | CMF, XYZ, chromaticity, Planckian locus, CCT/Duv, similarity | External references, counterexamples, tolerances |
| 02 | Spectral engineering | Spectrum validation, interpolation, gel transmission, stacked profiles | Hand-calculated cases, energy/coverage checks |
| 03 | Fixture intelligence | Fixture schema, provenance, uncertainty, JSON, matching | Round trips, invalid records, unknown-field tests |
| 04 | Temporal/camera | Flicker, sampling, aliasing, shutter/frame-rate and rolling-shutter estimates | Synthetic waveforms with known frequencies and failure cases |
| 05 | Lighting intelligence | Key/fill, multi-fixture analysis, recommendations | Evidence-basis audit and missing-data tests |
| 06 | CLI/application | CLI integration, deterministic reports, examples | End-to-end command outputs and exit codes |
| 07 | Test/performance | Regression suite, Python matrix, benchmarks | Raw logs, environment, medians, test counts |
| 08 | Independent falsifier | Challenge all scientific and engineering claims | Reproducible counterexamples; no implementation ownership |

## Coordination rules

- Agent 00 assigns work only after the current main and integration branch are reconciled.
- Agents 01–07 must state exact files and interfaces before overlapping edits.
- Agent 08 receives implementation and test artifacts after the implementation is frozen for review; it must not rely solely on the implementer's tests.
- The implementer cannot approve its own work.
- No agent may fabricate measured fixture/gel data or cite a synthetic test as external validation.
- Agents must return commit SHAs, changed files, commands, raw results, limitations and unresolved findings.
- If Apple Cider is unavailable, record `BLOCKED` for conductor execution and use a clearly identified approved fallback. Do not attribute work to an unavailable orchestrator.