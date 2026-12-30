# STACKALIGN-FALSIFICATION-HARNESS

**Work order:** `STACKALIGN-FALSIFY-001`  
**Objective:** demonstrate failure handling and resistance to hostile conditions.

Create isolated, disposable fixtures and inject:
- malformed, oversized, truncated and ambiguous input;
- hostile filenames, traversal, symlink file/ancestor and permission changes;
- concurrent writers, inode replacement, race windows and lock contention;
- interrupted writes, process termination, disk exhaustion and read-only filesystem;
- corrupted/tampered backup manifests, missing components, bad keys and partial archives;
- MariaDB clean-target restore failure, data mismatch, snapshot failure and rollback failure;
- unauthorized operation attempts, malformed argv, environment poisoning and secret leakage;
- TLS challenge/DNS failure, invalid chain, failed reload and renewal interruption;
- Nginx/Apache invalid config, activation race and rollback failure.

Required evidence: each test states preconditions, exact command, fixture isolation, expected safe behavior, observed behavior, exit code, cleanup and commit SHA. Include negative controls and prove the injection actually occurred. A test that only exercises a happy path is not adversarial evidence.

Never run destructive tests on production, operator data or an unapproved host. Do not use real credentials; use disposable secrets. Tests must fail if unsafe side effects occur. Record skipped/unavailable tests as NOT RUN with a specific reason.
