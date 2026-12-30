# LUX M3 — Evidence Requirements

**Parent:** `PPP-LUX-M3-FINAL-ENGINEERING-002`

## Evidence status vocabulary

Use only `VERIFIED`, `IMPLEMENTED — NOT VERIFIED`, `NOT RUN`, `BLOCKED`, `INSUFFICIENT EVIDENCE`, `FAILED`.

## Required evidence ledger fields

Each item records:
- Work-order ID and acceptance gate.
- Status.
- Repository and branch.
- Base SHA and tested head SHA.
- Changed file paths.
- Exact command.
- Exit code.
- Exact test count and pass/fail/skip counts.
- Python and OS versions.
- CI workflow/run ID and job matrix.
- Artifact/log URL where available.
- Reference dataset source, edition, license, range, sampling interval, interpolation and SHA-256.
- Benchmark environment, warm-up, repetitions, sample count, median and raw result location.
- Reviewer identity/role and independence statement.
- Findings, limitations and follow-up.

## Evidence rules

- A CI pass applies only to the exact tested commit and workflow.
- A prior successful commit does not verify later code changes.
- A hash proves byte identity, not dataset authority, licensing or measurement accuracy.
- Synthetic data is not external scientific validation.
- Documentation is not execution evidence.
- A skipped test is not a passing test.
- A benchmark without a reproducible procedure is not a performance claim.
- A green status must not be shown without a corresponding verification record.
- Preserve raw logs and counterexamples; summarize them without replacing them.
- Final report must list unresolved gates and must not imply full acceptance while any required gate remains open.