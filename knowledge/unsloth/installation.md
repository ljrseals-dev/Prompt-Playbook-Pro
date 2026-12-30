# Installation Profiles

## Technical explanation
The upstream README documents `UNSLOTH_NO_TORCH=1` as a lightweight install path. It describes GGUF models, images, speech and documents (plus MLX models on Apple Silicon) and states training requires the full install. This is a conditional packaging profile, not a universal dependency guarantee.

## Sources
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/pyproject.toml
- https://unsloth.ai/docs/get-started/install/docker

## Example
Document the exact installer source and inspect it at the pinned revision before execution. `UNSLOTH_NO_TORCH=1` is a documented setting; installation is NOT RUN in this work order.

## Failure conditions
Wrong Python/OS/architecture wheels, incompatible accelerator stack, resolver selecting stale package versions, missing native runtime.

## Security
No `curl | sh` or `irm | iex` execution until script contents and hashes are reviewed and the user authorizes installation. Use isolated destination and least privilege.

## Acceptance
Install size/time, dependency inventory, startup, loopback binding and rollback evidence.

## Pinned no-PyTorch profile nuance

The upstream README advertises no-PyTorch support for multiple tasks, including GGUF, images, speech, documents and MLX on Apple Silicon. However, the pinned studio/backend/requirements/no-torch-runtime.txt header explicitly calls that requirements set “no-torch (GGUF-only) mode” and says it is installed with --no-deps to prevent transitive torch resolution. pyproject separately defines huggingfacenotorch and Diffusers extras, while audio/torchcodec extras are version- and platform-gated. The upstream CI no-torch smoke specifically installs with --no-torch and tests GGUF/API/vision; the Studio contract suite separately installs CPU PyTorch.

Therefore do not assume the broad README capability list and the GGUF-only requirements profile are the same runtime. Validate each no-torch workload independently and inspect installed packages. No installation or test was performed here.
