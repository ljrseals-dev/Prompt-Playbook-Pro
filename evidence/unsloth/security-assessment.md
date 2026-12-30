# Unsloth Security and Installer Source Assessment

Pinned source: 286bf614d873407cbeff6c5cd54a4abe1c7eedd6  
Status: SOURCE REVIEW ONLY — NO INSTALL OR SECURITY TESTS EXECUTED

## Installer behavior observed

The pinned install.sh and install.ps1 are large installers (9,119 and 11,253 lines respectively). Their source supports an isolated Studio home, a no-PyTorch mode, skip-autostart, cache isolation and a no-rollback option. The Linux/macOS installer can install a user systemd/launchd service. In the pinned shell installer, those services default to host 127.0.0.1 and port 8888; explicit environment variables can override the bind host to 0.0.0.0 for LAN access.

The installer has download helpers and obtains dependencies/artifacts from multiple hosts (package indexes, Python/uv distributions, Node/npm, PyTorch index when selected, and other upstream sources). The exact download set depends on platform, profile and host. This is why the installer must be reviewed and run only in an approved isolated destination with an explicit network policy.

The Linux installer can attempt to install bubblewrap. It tests whether bwrap can create a namespace sandbox. If bwrap is absent or blocked by AppArmor/container policy, the installer explicitly reports that tool calls run with software safeguards rather than an OS sandbox. Do not treat software safeguards as equivalent to kernel-enforced isolation.

The installer health check queries 127.0.0.1:<port>/api/health and verifies an install-specific root identifier when present. This is an installer self-check, not proof that all API endpoints are authenticated.

## Backend policy observations

- Pinned backend sets OpenAPI path to /openapi.json.
- Backend sets app.state.secure only when UNSLOTH_SECURE=1.
- host_policy.py identifies 127.0.0.1, localhost and ::1 as loopback aliases.
- systemd and launchd user service helper invocations default to 127.0.0.1.
- CORS policy is mode-dependent. In ordinary non-desktop-lockdown mode the helper returns wildcard origin; in desktop API-only non-secure mode it restricts to Tauri/loopback origins and optional configured origins.
- CORS is not authentication, network isolation or a substitute for an authorization policy.

## Security implications

1. Keep Studio bound to loopback unless a user explicitly approves LAN exposure.
2. Do not expose port 8888 publicly or assume a Cloudflare/remote connector is required for local integration.
3. Before enabling tools, verify whether bubblewrap actually works on the host. If not, mark OS isolation unavailable and disable high-risk tools.
4. Do not rely on the GGUF template scanner or CORS to sandbox a model.
5. Keep local file access, remote connectors, computer use, browser use and MCP tool permissions disabled for a minimal provider integration.
6. Verify API authentication separately for each endpoint and caller type.
7. Use a disposable environment for malicious-template, path traversal, resource exhaustion and cancellation tests.

## Required execution evidence

- Listener address and port from OS socket inspection.
- Authenticated and unauthenticated route tests.
- CORS tests from untrusted origins.
- bwrap presence and namespace test output, or explicit NOT SUPPORTED on host.
- File access/path traversal tests.
- Job cancellation, resource caps and service termination tests.
- Logs with credentials and private media redacted.

## Acceptance

All findings above are SOURCE-VERIFIED from pinned source. Installer execution, OS sandbox operation, auth tests, CORS tests, adversarial tests and runtime exposure checks remain NOT RUN.


## Docker deployment source observations

Pinned docker/Dockerfile.studio describes Studio on port 8000, JupyterLab on 8888 and optional SSH on 22. It documents generated Studio/Jupyter passwords printed to logs unless supplied by environment. SSHD is disabled by default unless an SSH public key is provided. The Dockerfile comments state services run as root in this image (non-root parity is a follow-up). The sample docker run uses host port mappings without explicit 127.0.0.1 binding; such mappings can expose services on all host interfaces. For local-only use, bind each published port explicitly to 127.0.0.1 and do not publish SSH unless separately approved.

This container profile is not automatically equivalent to the desktop local-only defaults. Container build/run, auth and network exposure were NOT RUN.


## Windows Smart App Control signed-library mechanism

Pinned source unsloth/_windows_signed_files.py checks the Windows Smart App Control registry setting and opt-out environment variable. It fetches a signed_files.json manifest over HTTPS, checks ZIP archive SHA-256 against manifest, checks the installed old file hash and replacement new file hash, and verifies the PE replacement changes only checksum/certificate table fields and appends certificate data. It skips unchanged/modified files that do not match the exact expected hash. The mechanism is conditional on Smart App Control and can be disabled with UNSLOTH_SIGNED_FILES=0.

The manifest itself is not independently signed by this code; transport is HTTPS and the archive/file digests are checked against that manifest. The auxiliary Windows-signed-files release points to mutable main. No assets were downloaded and no Authenticode or Smart App Control behavior was tested on a Windows host.
