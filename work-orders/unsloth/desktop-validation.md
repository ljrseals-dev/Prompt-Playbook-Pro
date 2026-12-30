# Work Order — Unsloth Desktop Validation

**ID:** `PPP-UNSLOTH-DESKTOP-VALIDATION-001`  
**Parent:** `PPP-UNSLOTH-CREATIVE-STUDIO-LEARNING-INTEGRATION-001`  
**Status:** BLOCKED — explicit installation authorization and host inventory required

## Objective

Validate an isolated Unsloth Desktop/Studio installation without disturbing existing project environments or downloading large model weights.

## Required preflight

- User-approved target host and OS/version.
- CPU architecture, RAM, GPU model/VRAM, driver and available storage.
- Chosen install destination and rollback plan.
- Explicit decision on whether dependency downloads are allowed.
- Network policy: loopback only unless separately approved.
- Select lightweight/no-PyTorch profile or full training profile; never infer one from another.

## Profiles

1. Lightweight inference: test `UNSLOTH_NO_TORCH=1`; inspect actual package graph and startup behavior.
2. Media: separately establish image/video/audio dependencies and hardware requirements.
3. Training: full PyTorch/backend stack, only with explicit authorization.
4. Developer/QA: source checkout, test extras and pinned toolchain.

## Required measurements

Installer bytes, installed bytes, dependency list, install time, startup time, process tree, listening sockets, disk writes, and exact package versions. Hash downloaded installer artifacts and retain source URL.

## Safety

- Do not pipe an uninspected mutable installer script directly into a privileged shell.
- Inspect installer source at the pinned revision.
- Do not run as administrator/root unless a documented operation requires it and the user authorizes it.
- Confirm loopback binding and no unexpected public/LAN listeners.
- No model weights are downloaded in this validation work order.

## Acceptance

Install and uninstall/rollback in an isolated destination; demonstrate clean environment inventory; verify service binds loopback; no unauthorized network listeners; no model files downloaded; record all deviations. If host hardware or installation is unavailable, mark each relevant test NOT RUN.
