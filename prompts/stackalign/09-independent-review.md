# STACKALIGN-INDEPENDENT-SECURITY-REVIEW

**Work order:** `STACKALIGN-REVIEW-001`  
**Role:** independent reviewer; do not rely on the implementation author's summary as proof.

Re-fetch base and head, inspect the complete diff and relevant call paths, reproduce tests where possible, and construct at least one plausible bypass or failure for every security claim.

Challenge:
- privilege boundaries, allowlists, environment and argv handling;
- authorization assumptions and implicit privilege;
- filesystem ownership, symlinks, traversal, TOCTOU and race handling;
- secret storage, logging, process arguments and diagnostic bundles;
- backup completeness, authenticity, restore safety and rollback;
- tenant isolation and cross-tenant access;
- dependency pinning, hashes, provenance and update channels;
- SELinux/systemd controls, resource limits and fail-closed behavior.

For each finding include severity, affected path/line, attack preconditions, reproducible steps, observed result, expected result, impact, fix recommendation and retest criteria. Separate confirmed vulnerabilities from hypotheses and unavailable test environments.

Do not approve merely because tests pass or the author explains intended behavior. Verify exact-head CI and independent evidence. A review may be `COMMENT`, `REQUEST_CHANGES` or `APPROVE`; do not approve when required evidence is absent. Never execute destructive tests on production or real user data.
