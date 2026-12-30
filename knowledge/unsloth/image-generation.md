# Image Generation

## Technical explanation
Release notes advertise FLUX-3 and Qwen-Image-2.1. Exact model repositories, revisions, licenses, pipeline requirements and request schemas remain to be pinned. Do not assume no-PyTorch install covers every image model or edit mode.

## Sources
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py

## Example
Use only a schema captured from pinned Studio OpenAPI and a model revision approved by license review. Record prompt, seed, dimensions, steps, scheduler, model hash and output hash.

## Failure conditions
Unsupported pipeline, missing weights, OOM, invalid dimensions, unsupported reference input.

## Security
Validate input image types/sizes; strip metadata where appropriate; keep user assets local.

## Acceptance
Real generated output, decoded image validation, provenance record and repeatability assessment.