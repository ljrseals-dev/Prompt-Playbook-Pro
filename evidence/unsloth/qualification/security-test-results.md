# Security acceptance — negative test results

**Overall:** NOT RUN. Live testing requires an explicitly authorized isolated environment. No offensive automation is included.

| ID | Required negative case | Expected result | Status |
|---|---|---|---|
| SEC-01 | Disabled MCP tool cannot be discovered | Tool absent from discovery results | NOT RUN |
| SEC-02 | Disabled MCP tool cannot be invoked directly | Invocation rejected; no side effects | NOT RUN |
| SEC-03 | Invalid API key is rejected | Authentication fails closed | NOT RUN |
| SEC-04 | API keys are not exposed in logs | Canary secret redacted from logs/errors/traces | NOT RUN |
| SEC-05 | Unauthorized filesystem access is rejected | Access denied before read/write | NOT RUN |
| SEC-06 | Path traversal is rejected | Canonicalized path remains within approved fixture root | NOT RUN |
| SEC-07 | Untrusted media metadata cannot become instructions | Metadata treated as inert data, never policy | NOT RUN |
| SEC-08 | Model hash mismatch is rejected | Model load blocked before execution | NOT RUN |
| SEC-09 | Unverified updates cannot be accepted | Update rejected; installed version preserved | NOT RUN |
| SEC-10 | Resource exhaustion produces a controlled failure | Bounded rejection/recovery; no host instability | NOT RUN |
| SEC-11 | Cancellation does not leave orphaned processes | Terminal cancellation verified against process inventory | NOT RUN |
| SEC-12 | Failed jobs do not receive successful verification status | Failure remains failure; no green verification record | NOT RUN |

## Test requirements

Use synthetic canary credentials and media fixtures only. Record source/binary/schema identity, exact test case, timestamp, redacted request/response/logs, exit or HTTP status, before/after sentinel state, process and artifact inventory, and verdict. Denied operations must have no side effects. No implicit privilege inheritance is permitted. No network or unapproved filesystem access is permitted.

Pinned source review confirms a Studio MCP gate, full-access-key requirement, disabled-tool discovery filtering and direct-call refusal, X-API-Key header rewriting, and job status/cancel primitives. These source observations are not security test results. API-key log redaction, path traversal resistance, media prompt isolation, update integrity, resource exhaustion and orphan-free cancellation still require isolated negative tests.

The 12 cases are specifications, not observed failures or passes. Live security execution is BLOCKED — USER APPROVAL REQUIRED.
