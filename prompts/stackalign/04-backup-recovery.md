# STACKALIGN-BACKUP-RECOVERY

**Work order:** `STACKALIGN-P0-BACKUP-001`  
**Objective:** prove backup completeness and recoverability before enabling destructive restore.

Inventory existing backup/restore commands, formats, manifests, credentials, database engine/version assumptions, storage destinations and retention. Do not assume an archive is complete or a hash proves authenticity.

Design and implement:
- versioned manifest with enumerated components, sizes, SHA-256, timestamps, format/version and provenance;
- manifest integrity and authenticity model stated separately (hash alone is not a signature);
- encryption at rest and in transit where applicable; protected key custody, rotation and recovery;
- explicit secret exclusion/redaction and least-privilege access;
- backup consistency/quiescence rules, retention, destination capacity and write verification;
- incomplete/interrupted backup detection and cleanup;
- destination read-back verification and immutable/off-host copy policy where supported;
- MariaDB clean-target restore procedure with version compatibility and data-level assertions;
- pre-restore snapshot, rollback, failure recovery and operator confirmation;
- measured RPO/RTO with workload and environment stated.

Required tests: corrupt/truncated archive, modified manifest, missing component, hash mismatch, wrong key, unavailable destination, disk full, interrupted upload, partial database dump, failed clean-target restore, pre-restore snapshot failure, rollback failure and process termination.

**Gate:** until a disposable MariaDB clean-target restore, data assertions, pre-restore snapshot, rollback and failure injection all pass, implement/read-only verify/preflight only. No destructive restore on production or operator data. A successful archive command, archive listing or checksum alone is not recoverability evidence.

Report exact artifact/manifest hashes, database versions, commands, data assertions, elapsed restore time, measured RPO/RTO, environment and exact commit/CI. Otherwise classify `INSUFFICIENT_EVIDENCE`.
