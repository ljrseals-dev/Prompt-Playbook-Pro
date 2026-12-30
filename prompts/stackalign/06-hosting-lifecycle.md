# STACKALIGN-HOSTING-LIFECYCLE

**Work order:** `STACKALIGN-P1-HOSTING-001`  
**Objective:** define a safe, reversible hosting lifecycle for supported server modes.  
**Dependency:** accepted P0 configuration and security gates.

Build separate, reviewable Nginx, Apache and hybrid lifecycle slices. For each: inspect, plan, render, validate, stage, activate, disable, remove, preserve operator-owned configuration and rollback. Define administrator-managed versus independent-user modes explicitly.

Never activate a generated configuration until the target daemon's syntax validation succeeds against the exact staged artifact and its dependency graph. Record artifact hashes and the validator/version. Activation must be atomic where possible and must have a tested rollback. Never overwrite operator-managed includes or silently change unrelated virtual hosts.

Test duplicate names, invalid directives, missing includes, symlinked paths, permissions, port conflicts, service unavailable, validation failure, reload failure, interrupted activation, rollback failure, disable/remove preservation and cross-site access attempts.

No host mutation during development or CI. Privileged host application requires a separate operator-authorized work order, explicit target, preflight, backup and rollback. Keep independent-user hosting blocked until tenant isolation is independently accepted.
