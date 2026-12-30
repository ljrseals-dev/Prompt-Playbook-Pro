# Architecture and Release Baseline

## Technical explanation
Unsloth is documented as Desktop, Studio and Core. Treat these as separate product/deployment surfaces. Studio contains a frontend and Python backend; source route registration separates OpenAI-compatible `/v1` routes from Unsloth-specific `/api/inference` routes. GGUF chat, diffusion/media and training are distinct runtime classes.

## Sources
- Pinned release: https://github.com/unslothai/unsloth/releases/tag/v0.1.944-beta
- Backend (mutable main reference): https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py
- Package metadata: https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/pyproject.toml

## Example
Record the product surface, server version, source revision, backend type and model task before integrating. Do not use mutable `main` as a substitute for pinned release source.

## Failure conditions
Tag/source mismatch, missing API schema, runtime version mismatch, unsupported model task.

## Security
Do not infer trust from a verified Git commit alone. Keep Desktop tools and remote exposure disabled unless authorized.

## Acceptance
Pinned source inventory, module graph and version handshake independently reviewed.