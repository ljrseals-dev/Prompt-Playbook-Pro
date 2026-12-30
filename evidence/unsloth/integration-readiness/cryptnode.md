# Cryptnode Integration Readiness

**Target:** `ljrseals-dev/Cryptnode`  
**Scope:** defensive-only assistance.  
**State:** DESIGN ONLY; target repository untouched.

## Allowed candidate uses

Local security documentation, defensive report summarization, vulnerability-intelligence enrichment, offline model-assisted analysis and evidence-preserving workflows.

## Explicitly prohibited

No offensive automation, exploit generation or execution, unauthorized scanning, autonomous exploitation, credential attacks, persistence, evasion, malware, high-risk tooling or tool invocation that changes external systems. No MCP, shell, browser, computer-use, arbitrary filesystem or autonomous agent execution.

## Adapter boundary

Expose only a narrowly allowlisted chat/completion operation after schema capture. The application remains the policy authority and must treat model output as untrusted advisory text. Model output cannot authorize actions, change severity, close findings or modify evidence. Preserve source records and hashes.

## Authentication and offline behavior

Per-Cryptnode least-privilege inference credential; loopback only; network egress disabled by default; no remote fallback. No permission inheritance from Studio, other applications or users. Any API key with broader rights is unacceptable.

## Acceptance criteria

Captured chat schema; exact approved model revision/license and hashes; offline synthetic defensive-report summarization; provenance and source citation preservation; prompt-injection tests; refusal/authorization tests; proof no tool or network side effects occur; deterministic policy boundary review.

**Unresolved:** exact model/revision, local runtime/hardware, data retention, approved vulnerability feeds and target-side policy enforcement. NOT RUN.
