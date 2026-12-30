# STACKALIGN-CONFIG-INTEGRITY

**Work order:** `STACKALIGN-P0-CONFIG-001`  
**Objective:** make configuration parsing, validation, migration and persistence fail closed.

Inspect current main, schema docs, parser, every caller, writer, locks, historical config PRs and tests. Do not recreate merged functionality. Never use shell `source`, `eval`, dynamic shell execution, or executable config formats to interpret configuration.

Required design and implementation:
- explicitly versioned, typed schema; reject unknown keys and unsupported versions;
- deterministic duplicate-key, section, default and precedence rules;
- migration as a separate preview/plan and transactional operation; preserve original and rollback;
- canonical path checks; reject symlinked file and unsafe ancestors; ownership and mode checks;
- no-follow/open-file identity checks where available; document residual TOCTOU limits;
- same-filesystem staging, restrictive temporary permissions, lock semantics, atomic replacement and cleanup;
- concurrency behavior and crash recovery; distinguish atomic visibility from fsync/power-loss durability.

Tests: malformed/truncated input, duplicate keys, unknown keys, wrong types, unsupported schema, path traversal, symlink file/ancestor, ownership/mode, lock contention, hostile concurrent replacement, interrupted staging, disk-full, process kill, stale lock, migration rollback and preservation. Never delete a lock automatically without proving ownership and liveness.

Validation command: repository-supported config test targets plus `make security`, `make lint`, `make headers`, `make test` where applicable. Record exact outputs, environment, exit codes, head SHA and CI run IDs.

No config apply, service restart, migration of live host state, or privileged mutation without explicit operator authorization and a tested rollback. Completion requires independent review of parser/writer trust boundaries. If crash durability or race safety is not demonstrated, state the limitation; do not overclaim.
