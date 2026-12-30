# Security Acceptance Checklist

**Baseline:** Unsloth Creative Studio source pin `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`.  
**Status:** source review in progress; executed security tests NOT RUN.

## Mandatory invariants

- [ ] Treat prompts, documents, templates, model output, tool output and metadata as untrusted data.
- [ ] Hashes prove byte integrity only; establish provenance and trust independently.
- [ ] No implicit permission inheritance across users, projects, chats, tools or providers.
- [ ] Loopback-only binding by default; no LAN/public exposure without explicit approval.
- [ ] No green verification state without a durable evidence record.
- [ ] No voice cloning without explicit, recorded consent and authorization for the source voice.
- [ ] No arbitrary execution through MCP, prompts, model output or generated files.
- [ ] No secrets in logs, traces, fixtures, prompts, generated artifacts or crash reports.
- [ ] No unreviewed model downloads, install scripts or mutable "latest" artifacts.
- [ ] Fail closed on unknown model revision, license, permission, route, provenance or integrity state.

## Boundary review

| Area | Required evidence | Current state |
|---|---|---|
| Sandbox | OS-level process/filesystem/network isolation tests, escape tests and fallback behavior | Source inspected; execution NOT RUN |
| Authentication | Unauthenticated/invalid/expired token tests for every exposed route | NOT RUN |
| Loopback | Confirm actual listener address and reject unsafe override by default | Source/default review only; NOT RUN |
| CORS | Exact allowed origins, credential behavior and hostile-origin tests | Source review only; NOT RUN |
| Process isolation | Child process inventory, privilege, environment and inherited secrets | NOT RUN |
| MCP | Per-tool allow/ask/off behavior; deny-before-side-effect tests | Docs/source reviewed; execution NOT RUN |
| Updater | Signature, hash, downgrade/replay and origin verification | NOT RUN |
| Docker | User identity, capabilities, mounts, ports, network, secrets and read-only filesystem | Source/sample config review only; NOT RUN |
| Artifact integrity | Recompute SHA-256 and bind manifest to model revision and license | No artifacts downloaded; NOT RUN |
| Voice consent | Missing, revoked, mismatched and unauthorized consent negative tests | NOT RUN |

## Review rules

1. Source inspection must be labeled SOURCE-CONFIRMED, not VERIFIED security.
2. A software fallback is not an OS sandbox. If bubblewrap is absent/fails, record the reduced isolation.
3. A loopback default does not prevent an explicit unsafe bind override.
4. A Docker example is not secure merely because it runs locally; verify effective UID, capabilities, ports and mounts.
5. Denied operations must be tested for zero side effects.
6. Preserve redacted logs and exact test commands; never retain secrets.

**Acceptance:** every item has an evidence record or remains explicitly blocked. No security pass is claimed here.
