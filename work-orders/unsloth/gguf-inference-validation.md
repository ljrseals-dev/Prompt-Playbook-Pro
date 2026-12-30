# Work Order — GGUF Inference Validation

Work order: PPP-UNSLOTH-GGUF-INFERENCE-VALIDATION-001  
Status: PREPARED — NOT EXECUTED

## Objective

Validate a single approved GGUF chat model using the pinned Unsloth lightweight inference profile and the actual local API.

## Prerequisites

- Approved host inventory and storage budget.
- Explicit authorization to download one named model.
- Exact model repository and immutable revision.
- Model license review and allowed-use record.
- SHA-256 artifact manifest and chat-template review.
- Pinned Unsloth release and installer digest.
- Confirm no-PyTorch profile selected; no training packages installed.

## Procedure

1. Install only the pinned lightweight profile in an isolated environment after approval.
2. Record package inventory and confirm PyTorch absence.
3. Start Studio with loopback-only listener; verify exact bind address and auth.
4. Query /openapi.json and /v1/models; record schema digest and model identity.
5. Plan model load, inspect the plan and resource estimate, then load the exact GGUF revision.
6. Run deterministic short prompt, multi-turn prompt, context boundary and invalid-request tests.
7. Exercise model status and unload; confirm no resident model process remains.
8. Record latency, tokens/sec if reported, CPU/RAM/VRAM/disk, startup/load/unload time and output hash.
9. Run negative tests for malformed template/metadata, wrong hash and unavailable model.

## Security

Do not allow remote code, untrusted tools, external URL fetches or public network exposure. Template scanner result is not an OS sandbox. No model output may authorize actions.

## Acceptance

Real model load, prompt/response, status, unload, package inventory and telemetry evidence. A mock response is not a pass. Current status: NOT RUN.
