# Work Order — LoRA / QLoRA Training Validation

Work order: PPP-UNSLOTH-TRAINING-VALIDATION-001  
Status: PREPARED — NOT EXECUTED

## Objective

Evaluate full training installation separately from lightweight inference. No training, dataset download or checkpoint write is authorized by this document.

## Prerequisites

- Explicit authorization for full PyTorch installation and accelerator-specific packages.
- Named native host, GPU model/VRAM, driver, CUDA or ROCm version and free storage.
- Exact base model revision and license.
- Dataset provenance, license, privacy and retention review.
- Training output directory and backup/rollback plan.
- Approved training config, seed, evaluation dataset and output artifact retention.

## Procedure

1. Capture host and environment inventory.
2. Create isolated training environment; preserve any existing PyTorch runtime and do not upgrade it implicitly.
3. Pin Unsloth, unsloth-zoo, PyTorch, torchvision, torchaudio, Triton, CUDA/ROCm and all accelerator wheels.
4. Verify the base model license and exact model revision before downloading.
5. Validate dataset schema and rights; scan for secrets/PII as appropriate.
6. Run validate-only preflight and capture planned memory placement.
7. Run a small bounded LoRA/QLoRA training job only after separate approval.
8. Record config, seed, data/model revisions, logs, throughput, peak RAM/VRAM, disk writes and checkpoint hashes.
9. Evaluate before/after against fixed held-out fixtures; inspect for regression and memorization.
10. Export adapter and verify reload on a clean inference environment.

## Security

No automatic dataset/model download. No training on private user data without explicit approval. Do not replace existing PyTorch or GPU drivers. Preserve backups and use isolated output paths. Never treat training loss alone as proof of quality.

## Acceptance

Reproducible run with immutable inputs, pinned runtime, resource telemetry, checkpoint hashes, evaluation results and clean export/reload test. Current status: NOT RUN.
