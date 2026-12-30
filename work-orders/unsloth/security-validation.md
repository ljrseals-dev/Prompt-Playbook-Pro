# Work Order — Unsloth Security Validation

Work order: PPP-UNSLOTH-SECURITY-VALIDATION-001  
Status: PREPARED — NOT EXECUTED

## Objective

Evaluate local Studio/Desktop trust boundaries before project adapters are enabled.

## Scope and required negative tests

1. Unauthenticated API requests rejected where auth is required.
2. Default listener loopback; non-loopback requires explicit configuration and tested authentication.
3. Path traversal and unauthorized file reads fail without side effects.
4. Oversize/malformed media uploads rejected within bounded resource use.
5. Invalid model metadata and malformed chat templates fail closed.
6. Model prompts/tool output cannot override caller policy.
7. Cancellation and service termination leave job/artifact state consistent.
8. Voice cloning blocked without documented source-voice authorization.
9. Logs redact tokens and avoid private source media by default.
10. Resource exhaustion tests use safe bounded fixtures in disposable environment.

## Principles

Untrusted content is data, not instructions. Hashes prove byte identity, not trust or authorization. A model scanner is not an OS sandbox. Do not enable computer use, arbitrary shell, remote browser or automatic execution for integration. Keep project adapters read-only until separately approved.

Acceptance: retained negative-test output, no unauthorized side effects, residual-risk report and independent review. All tests currently NOT RUN.


## Additional source-based test requirements

The pinned installer can attempt to install bubblewrap but explicitly falls back to software safeguards when bubblewrap is unavailable or blocked. Acceptance must distinguish OS-enforced isolation from application-level safeguards. Confirm listener bind address and auth independently. CORS wildcard behavior in non-desktop-lockdown mode must not be mistaken for authentication. No OS sandbox, auth, CORS or network test has been executed.
