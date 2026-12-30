# STACKALIGN-REPOSITORY-RECONNAISSANCE

**Work order:** `STACKALIGN-RECON-001`  
**Repository:** `ljrseals-dev/StackAlign`  
**Objective:** produce a factual, reproducible inventory before any edit.

Inspect current main SHA and commit history; all branches and tags; open/closed/merged/draft PRs; workflow definitions and exact-head runs; source tree; tests and fixtures; docs; dependency manifests; privilege boundaries; filesystem writes; network behavior; service/package actions; config and backup/restore paths.

For each capability, distinguish: declared in docs, present in source, reachable from CLI, covered by tests, passed in CI, verified on a real EL host, independently reviewed. Identify the exact path and commit for each claim.

Reconcile old branches/PRs by status and ancestry. Never copy an unmerged branch wholesale. Preserve useful work; identify stale, duplicate, contradictory or superseded work. Inspect the actual diff before describing a PR.

Required deliverables:
- baseline SHA and timestamp;
- branch/PR inventory, including draft and closed PRs;
- architecture and data-flow map;
- CLI command inventory and side-effect classification;
- privilege, secret, network and filesystem boundary map;
- CI workflow/job inventory with exact run IDs and head SHAs;
- capability/evidence matrix and dependency graph;
- prioritized findings with confidence and limitations.

Do not modify files, hosts, packages, services, credentials, databases, firewalls or configuration. If an endpoint or inventory is unavailable, say so; do not infer empty results.
