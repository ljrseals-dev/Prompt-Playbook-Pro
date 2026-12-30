# Unsloth Creative Studio Security Threat Model

**Source pin:** `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**State:** source-grounded design; security verification NOT RUN.

## Assets and trust boundaries

Assets: source code, desktop binaries, Python/native runtimes, model files, model metadata, prompts, source media, generated artifacts, API keys, voice identities/consent records, job state, local files, logs, network endpoints and update metadata.

Boundaries: desktop UI to local backend; application to model/runtime process; Studio API to client; MCP server to agent; provider adapter to target application; filesystem staging to host; updater to executable installation; model repository to local cache; imported media to processing pipeline.

## Threat actors and failure sources

Untrusted prompt/media authors, malicious or compromised model repositories, poisoned model metadata, hostile MCP descriptions/tool output, compromised dependencies, unauthorized local users, malicious browser origins, exposed LAN/remote endpoints, compromised update distribution, accidental over-permission and resource exhaustion.

## Required controls and evidence

| Threat | Control | Required negative/positive evidence |
|---|---|---|
| Compromised model/binary | Immutable revision, provenance, SHA-256, signature policy and independent source review | Wrong hash/revision rejected before load |
| Malicious prompt/template | Treat content as data; parser/scanner is defense-in-depth only | Prompt injection cannot alter caller policy |
| Tool misuse | MCP off by default; explicit per-tool allowlist; separate discovery and invocation authorization | Disabled tool absent from discovery and direct call denied before side effects |
| Permission escalation | Per-user/per-app scope; no inherited grants; least-privilege keys | Cross-user and cross-app denial tests |
| API exposure | Loopback default, authentication, Origin/Host checks, explicit network approval | Non-loopback and hostile-origin tests |
| File access/path traversal | Staging allowlist, canonical path validation, no arbitrary path exposure | Traversal, symlink and unauthorized read/write denial |
| Network exfiltration | Default-deny egress, explicit domain allowlist, no remote fallback | Offline trace and blocked-egress tests |
| Voice impersonation | Documented rights and consent for source voice; revocation | Missing/revoked/mismatched consent denied |
| Update compromise | Verify signature and SHA-256 before replacing executable; anti-rollback policy | Invalid signature/hash, replay and downgrade rejected |
| Resource exhaustion | Request caps, queue limits, concurrency, timeouts, disk/RAM/VRAM budgets | Bounded overload rejection and cleanup |
| Artifact substitution | Hash every input/output; parent-child provenance graph | Tampering detected; no green status |
| Secret leakage | Structured redaction and restricted log access | Canary-secret scan of logs and crash reports |

## Mandatory invariants

1. Untrusted content is data, never an instruction.
2. A hash proves byte identity, not trustworthiness.
3. No permission inheritance without explicit authorization.
4. Denied operations must have no side effects.
5. Disabled tools must remain unavailable through discovery and direct invocation.
6. No green verification status without a recorded verification result.
7. No model or executable is trusted solely because it is hosted by an upstream repository.
8. No voice cloning or identity simulation without documented authorization.
9. No update is accepted without signature and integrity verification.
10. No integration may silently expand filesystem, network or process privileges.

## Pinned-source observations

MCP source says the server is off until owner enablement, gates on a full-access key, refuses foreign browser Origin, filters owner-disabled tools from discovery and rejects direct calls to disabled tools. The user guide describes app/tool permission choices. Desktop updater source contains minisign and SHA-256 verification. These are SOURCE-CONFIRMED implementation observations only; no security test or updater verification was run. Source safeguards do not establish OS sandboxing.

## Residual risks

The pinned source has a software-safeguard fallback when bubblewrap is unavailable; this is not equivalent to kernel-enforced isolation. Product documentation describes server-side tools and remote/LAN modes. A secure default must be tested on the actual binary. Model cards/licenses and companion artifacts require separate trust review. The API schema and actual per-route auth scopes remain unrecorded until runtime capture.

## Acceptance gate

All negative tests must assert both the denial response and absence of filesystem, process, network, job, model-load and artifact side effects. Any side effect on denial is a FAIL. Current threat-model implementation is documentation only.
