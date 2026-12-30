# STACKALIGN-OPERATIONAL-EVIDENCE

**Work order:** `STACKALIGN-P1-EVIDENCE-001`  
**Objective:** diagnostics and a manifest-versus-evidence checker that cannot promote claims without proof.

Cover host OS/kernel/architecture, service status, database health, TLS/certificate chain, resource pressure, repository state, package provenance and recent operation history. Diagnostics must be read-only, bounded, deterministic and redact secrets, tokens, private keys, connection strings and sensitive user data.

Define stable operation IDs, structured events, consistent exit codes and audit records. Diagnostic bundles must include collection time, host/tool versions, command status and redaction metadata; never include secret material.

Implement a manifest-versus-evidence checker. Each capability record must include ID, claim, scope, platform, source commit/path, tests, CI run/head SHA, host evidence, reviewer and expiry/revalidation policy. States:
- `DECLARED`: specification only.
- `IMPLEMENTED`: source exists and is linked.
- `TESTED`: relevant test ran and passed at exact commit.
- `CI_VERIFIED`: required CI passed at exact head.
- `HOST_VERIFIED`: real target host acceptance evidence exists.
- `BLOCKED`: explicit prerequisite or safety gate prevents use.
- `INSUFFICIENT_EVIDENCE`: evidence missing, stale, ambiguous or not bound to exact artifact.

No automatic state promotion based on filenames, prose, checkboxes or a green unrelated run. The checker must detect mismatched SHAs, missing files, stale runs, missing negative tests, invalid state transitions and contradictory claims. Preserve Python as canonical read-only auditor; experimental C++ remains non-authoritative. Keep `llm-models` separate.

Test missing/stale/tampered evidence, mismatched head, absent workflow, skipped required job, stale host proof, expired evidence, invalid transition and redaction leakage.
