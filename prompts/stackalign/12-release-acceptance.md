# STACKALIGN-RELEASE-ACCEPTANCE

**Work order:** `STACKALIGN-RELEASE-GATE-001`  
**Objective:** decide whether a pinned StackAlign release is justified; default to experimental beta.

Pin release tag/commit, source archive hash, dependency versions and build provenance. Reconcile every capability claim with the manifest/evidence checker. Require accepted P0 configuration, backup/recovery, security and privilege/filesystem foundations before P1 hosting/TLS/diagnostics; P2 performance remains blocked until prerequisite acceptance.

Release evidence must include:
- AlmaLinux 9/10 and Rocky Linux 9/10 x86_64 integration on disposable real hosts;
- architecture-specific ARM64 evidence before ARM64 support claims;
- exact commands, outputs, exit codes, host images, kernel and package versions;
- backup/restore drill with clean-target MariaDB, data assertions, rollback and measured RPO/RTO;
- privilege, filesystem, tenant and secret-handling adversarial evidence;
- exact-head CI run IDs and independent review;
- upgrade, rollback and recovery instructions;
- operator documentation and known limitations;
- no telemetry, hidden remote config, bootstrap, implicit escalation, automatic downgrade or insecure fallback;
- M7 manual-only update and FTP exclusion preserved; `llm-models` remains separate.

Any critical unknown, missing real-host evidence, unverified restore, unresolved high-severity finding or inaccurate capability claim blocks release. Do not label the product production-ready based on CI fixtures or documentation. Output RELEASE-ACCEPTED or BLOCKED with a claim-by-claim evidence matrix.
