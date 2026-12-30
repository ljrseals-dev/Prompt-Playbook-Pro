# STACKALIGN-PR-ACCEPTANCE

**Work order:** `STACKALIGN-PR-GATE-001`  
**Objective:** accept one focused change at one exact head SHA.

Before review, confirm base branch and current main SHA, branch ancestry, changed files, PR state, draft status, dependencies, conflict state and complete diff. Ensure the PR body records objective, baseline SHA, branch/head SHA, files, implementation, security implications, tests, exact CI run IDs, limitations and blockers.

Required gates:
1. scope matches assigned work order; no unrelated changes;
2. no direct-main write, force-push, bypass or unauthorized host side effect;
3. exact-head applicable tests and required CI pass; no stale/unrelated green run;
4. negative/failure-injection tests match the risk;
5. platform contract is preserved;
6. independent review is complete and findings resolved;
7. documentation and evidence manifest match actual behavior;
8. rollback exists for permitted mutation.

Missing, skipped, cancelled, stale or failing required checks are not passes. Local tests must include exact commands, environment and exit codes. Distinguish fixtures from real-host tests. Keep PR draft until acceptance evidence is complete. Do not merge automatically; branch protection and repository policy must be checked, and explicit maintainer authorization is required.

Decision: ACCEPT, REQUEST_CHANGES or BLOCKED. Include exact evidence and residual risk. Never fabricate test output or review.
