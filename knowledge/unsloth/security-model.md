# Security Model

## Technical explanation
Unsloth release notes describe a GGUF chat-template scanner; README documents sandboxing and remote access controls. These controls must be evaluated independently and are not equivalent to a complete OS sandbox.

## Sources
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py

## Example
Threat model each boundary: model file, template, prompt, upload, plugin/tool, filesystem, process, network listener, API key and generated artifact.

## Failure conditions
Unauthorized bind address, missing authentication, path traversal, oversize body, unbounded job, unsafe tool invocation.

## Security
Fail closed; deny side effects on invalid input; localhost default; explicit LAN approval; no public exposure; consent-gated voice cloning.

## Acceptance
Adversarial test matrix and evidence logs; no green status without a verification record.

## Pinned installer and host-policy observations

The pinned install.sh/ps1 support isolated Studio home, no-PyTorch, skip-autostart, cache isolation and no-rollback controls. The Linux/macOS user service setup defaults to 127.0.0.1:8888; explicit environment variables can select 0.0.0.0 for LAN. The installer can attempt to install bubblewrap and tests whether it can create a namespace sandbox. If unavailable or blocked, it explicitly reports software safeguards rather than OS sandboxing. Do not treat those safeguards as kernel isolation.

The backend uses /openapi.json, sets secure mode only when UNSLOTH_SECURE=1, and has mode-dependent CORS policy. In ordinary non-desktop-lockdown mode its CORS helper returns wildcard origin. CORS is not authentication or network isolation. Verify API auth and listener exposure independently.

Source evidence: https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/install.sh ; https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/utils/host_policy.py ; https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py
