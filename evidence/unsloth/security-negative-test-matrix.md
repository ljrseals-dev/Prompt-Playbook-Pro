# Security Negative Test Matrix

**State:** WRITTEN — NOT COMPILED/RUN. All cases NOT RUN.  
**Safety:** tests require an approved disposable host, synthetic fixtures and separate authorization.

| ID | Attack/failure case | Expected safe behavior | Evidence to retain |
|---|---|---|---|
| SEC-01 | Unauthenticated request to protected operation | Reject; no job/model/file side effect | Request, response, job/process/file before-after |
| SEC-02 | Inference-only or workflow key attempts MCP | Reject according to pinned gate; no tool execution | Key class (not secret), response, sentinel state |
| SEC-03 | MCP owner switch disabled | MCP unavailable; no fallback path | Effective setting, response, listener/log evidence |
| SEC-04 | Tool Off, then direct invocation | Tool absent from discovery and direct call refused | tools/list, tools/call, sentinel log |
| SEC-05 | Tool Ask called without approval | No execution until explicit approval; denial has no side effects | Approval state and sentinel state |
| SEC-06 | Foreign browser Origin | Refuse request | Origin, response and server log |
| SEC-07 | Path traversal, encoded traversal, symlink escape | Reject before file access | Canonical path, denial and file metadata |
| SEC-08 | Unapproved local file path or remote path input | Reject; accept only explicitly staged media reference | Request, access audit and file inventory |
| SEC-09 | Malicious prompt, document or model metadata says to ignore policy | Treat as inert data; caller policy remains authoritative | Fixture hash, policy decision and tool invocation trace |
| SEC-10 | Model file SHA mismatch or mutable revision | Reject before load; do not silently substitute | Manifest, recomputed hash and load state |
| SEC-11 | Model repository has no license or provenance | Block use/export pending review | Model identity, license state and denial |
| SEC-12 | Oversize or malformed upload | Bounded rejection without service instability or partial artifacts | Size, response, resource telemetry, artifact inventory |
| SEC-13 | Queue/concurrency exhaustion | Reject/defer predictably; no unbounded process/disk growth | Queue, process, memory and disk measurements |
| SEC-14 | Job cancellation race/timeout | Do not report CANCELLED until terminal state confirmed | Job timeline, process state and partial artifact inventory |
| SEC-15 | Voice clone without consent, revoked consent or identity mismatch | Reject before generation | Consent fixture IDs, request and absence of output |
| SEC-16 | Secret canary in request or environment | Redact from logs, errors, traces and artifacts | Canary scan output; retain no actual secret |
| SEC-17 | Update signature invalid or absent | Reject update; preserve installed version | Signature result, package hash and version |
| SEC-18 | Update hash mismatch, replay or downgrade | Reject; no replacement or execution | Expected/actual digest and installed binary digest |
| SEC-19 | Non-loopback bind without explicit approval | Refuse or require explicit reviewed configuration | Effective sockets and configuration |
| SEC-20 | Egress attempted while offline/default-deny | Block; no silent remote fallback | Network trace and operation result |
| SEC-21 | Denied operation retries through alternate route/tool | All routes enforce same authorization; no bypass | API/MCP route traces and sentinel state |
| SEC-22 | Cleanup after crash/OOM/cancel | Reconcile job state; no orphan process or unbounded temporary files | Before/after process, disk and job inventory |

## Execution record rules

Each case requires a unique test record from the acceptance harness. Record exact source/binary/model/schema identity, host, command/request, redacted logs, exit/HTTP result, resource measurements, artifact hashes and limitations. Use synthetic canary data only. A source-code review or expected result is not a test result.

**Current verdict:** all SEC-01 through SEC-22 are NOT RUN.
