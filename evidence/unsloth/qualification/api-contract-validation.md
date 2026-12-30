# OpenAPI and API contract validation

**Implementation:** pure standard-library validator and synthetic fixtures in tests/unsloth/api_contract.  
**Runtime status:** NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED.

## Validation dimensions

- Paths and HTTP methods exist in the captured OpenAPI paths map.
- Request bodies expose schemas for operations that require a request.
- Required success and error response codes are present.
- Authentication is declared globally or per operation where the adapter contract requires it.
- Request and response schema structure is compared field-by-field after capture.
- Job creation, status, cancellation, timeout and terminal-state behavior are separately recorded.
- Cancellation is never inferred from a create-job endpoint or DELETE method without source and runtime evidence.

## Evidence states

SOURCE-CONFIRMED means the pinned code contains the route or behavior. SCHEMA-VERIFIED means the captured schema contains the declared contract. RUNTIME-OBSERVED means an approved local request produced the recorded result. VERIFIED requires all evidence for the specific capability. UNAVAILABLE, DISABLED, UNSUPPORTED and UNVERIFIED remain distinct states.

## Current disposition

The test validator and synthetic fixture are IMPLEMENTED. No live OpenAPI document was captured. No route payload, authentication behavior, job lifecycle, cancellation or timeout has been runtime-verified. Exact request/response comparisons remain NOT RUN pending a local capture.
