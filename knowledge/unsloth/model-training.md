# Model Training

## Technical explanation
The upstream package defines separate training-related extras and describes LoRA/QLoRA and other fine-tuning methods. The lightweight no-PyTorch profile is not a training profile; upstream says training requires full installation.

## Sources
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/pyproject.toml
- https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements

## Example
Training requires explicit authorization, pinned base model/dataset revisions, license checks, and a separate environment. No training run performed.

## Failure conditions
Unsupported architecture, missing accelerator kernels, incompatible versions, OOM, dataset/license failure.

## Security
Treat datasets as untrusted; prevent data leakage; track provenance and output adapter license.

## Acceptance
Reproducible config, training logs, checkpoint hashes, eval before/after and clean export test.