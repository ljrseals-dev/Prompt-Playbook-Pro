# Work Order — Unsloth Installation Validation

Work order: PPP-UNSLOTH-INSTALLATION-VALIDATION-001  
Status: PREPARED — NOT EXECUTED

## Objective

Reproduce pinned Unsloth Studio/Desktop install on a named Linux host, first using no-PyTorch profile, without altering system Python or installing large dependencies without approval.

## Required approvals

- Named host and OS release/architecture.
- Install directory and storage budget.
- Network policy for GitHub, Hugging Face and package registries.
- Permission to download selected desktop installer and dependency wheels.
- Model download approval is separate.
- Driver/runtime changes excluded unless separately approved.

## Procedure

1. Capture OS, kernel, architecture, Python, CPU, RAM, GPU/VRAM, driver, CUDA/ROCm/Vulkan/Metal and storage.
2. Pin tag and commit; verify tag and commit signature metadata.
3. Download only selected installer; recompute SHA-256 and compare GitHub release digest.
4. Inspect installer scripts/config before execution; do not pipe remote script directly to shell.
5. Use fresh isolated install directory and isolated package cache.
6. Set UNSLOTH_NO_TORCH=1 and disable auto-start for first install.
7. Record dependency inventory, download bytes, installed bytes and wall-clock time.
8. Start only after checking bind address; verify loopback and authentication.
9. Run health/model inventory without downloading weights.
10. Verify clean shutdown and rollback in isolated directory.

Acceptance: no system Python contamination; exact provenance; PyTorch absent in light profile verified from package inventory; loopback only; no model weights downloaded; install/start/stop/uninstall evidence retained. All steps currently NOT RUN. This document does not authorize installation.


## Additional installer boundary

The pinned Linux/macOS service installer defaults systemd/launchd to 127.0.0.1:8888. A 0.0.0.0 LAN bind is an explicit environment override. The installer can attempt to install bubblewrap; if bwrap is absent or cannot create a namespace, tool execution is described as having software safeguards rather than an OS sandbox. Do not treat this fallback as OS isolation. This validation work order does not authorize installer execution, package installation, driver changes or model downloads.


## Docker-specific safety gate

The pinned Studio Dockerfile runs services as root, exposes Studio/Jupyter ports and can print generated credentials to logs. If Docker is selected later, require explicit loopback-only port bindings, user-supplied secrets or protected generated-secret handling, and no SSH port publishing by default. Do not copy the upstream sample port mappings unchanged. Docker build/run is not authorized by this work order.
