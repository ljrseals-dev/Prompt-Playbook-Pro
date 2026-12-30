# Security Acceptance Checklist

**Baseline:** Unsloth Creative Studio source pin `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`.  
**Status:** source review only; executed security tests NOT RUN.

## Mandatory invariants

- [ ] Prompts, documents, templates, model output, MCP descriptions/tool output and generated artifacts are untrusted data, never authority.
- [ ] Hashes prove byte integrity only; provenance and trust are separate decisions.
- [ ] No implicit permission inheritance across users, chats, projects, tools or providers.
- [ ] No network exposure by default; bind to loopback unless separately approved.
- [ ] No green verification state without a durable evidence record.
- [ ] No voice cloning without explicit source-voice consent and authorization.
- [ ] No arbitrary execution through MCP, prompts, model output or generated files.
- [ ] No secrets in logs, traces, fixtures, prompts or generated artifacts.
- [ ] No unreviewed model downloads, install scripts or mutable `latest` artifacts.
- [ ] Fail closed on unknown model revision, license, permission, route, provenance or integrity state.

## Pinned MCP source observations

- `studio/backend/mcp_server.py` says the MCP server at `/mcp` is off until the owner enables it.
- `studio/backend/studio_mcp/gate.py` requires a valid full-access Studio API key; workflow keys and inference-only API keys are rejected. A foreign browser Origin is refused. When disabled, callers normally receive a 404-style response; only a valid full-access key can receive the explanatory disabled hint.
- `studio/backend/studio_mcp/tool_access.py` filters owner-disabled tools from discovery and refuses direct calls to disabled tools.
- `studio/backend/studio_mcp/profile.py` defines per-caller profiles and tool facts, including host-file and shared-app exposure constraints.
- `studio/MCP.md` documents per-app permissions (Ask before changes / Always ask / Always allow) and per-tool Allow / Ask / Off. This is a powerful capability; a restrictive integration should leave MCP off and not enable arbitrary tools.

These are source observations, not a security certification. Negative tests must demonstrate denied calls have zero side effects.

## Boundary review

| Area | Required evidence | Current state |
|---|---|---|
| Sandbox | OS process/filesystem/network isolation tests and fallback behavior | Source inspected; execution NOT RUN |
| Authentication | Valid/invalid/expired key and key-scope tests for every exposed route | Source inspected; execution NOT RUN |
| Loopback | Effective listener address and unsafe override rejection | Source/default review; execution NOT RUN |
| CORS | Exact allowed origins, credential behavior and hostile-origin tests | Source review; execution NOT RUN |
| Process isolation | Child process inventory, privilege, environment and inherited secrets | NOT RUN |
| MCP | Owner-off, tool Off/Ask/Allow and caller-profile tests; deny-before-side-effect | Source inspected; execution NOT RUN |
| Updater | Signature verification, hash, stale bundle, replay and downgrade tests | Source inspected; execution NOT RUN |
| Docker | Effective UID, capabilities, mounts, ports, network and secrets | Source/sample config review; execution NOT RUN |
| Artifact integrity | Recompute SHA-256 and bind manifest to model revision/license | No artifacts downloaded; NOT RUN |
| Voice consent | Missing, invalid, revoked and mismatched consent negative tests | NOT RUN |

## Desktop updater source evidence

Pinned `studio/src-tauri/tauri.conf.json` configures an updater endpoint and public key. `studio/src-tauri/src/desktop_updater.rs` implements minisign signature verification and SHA-256 checks for the downloaded bundle against its release record before installation. This is stronger evidence than merely seeing an updater key in configuration. It remains source-level evidence: no release bundle was downloaded, no signature was verified locally and no update was installed in this audit.

## Review rules

1. Source inspection must be labeled SOURCE-CONFIRMED, not VERIFIED security.
2. A software fallback is not an OS sandbox. If bubblewrap is absent/fails, record reduced isolation.
3. A loopback default does not prevent an explicit unsafe bind override.
4. Docker examples must be reviewed for actual user, capabilities, ports and mounts.
5. Denied operations must be tested for zero side effects.
6. Keep logs redacted; never retain secrets.

**Acceptance:** every item has an evidence record or remains explicitly blocked. No security pass is claimed here.
