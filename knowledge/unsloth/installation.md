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