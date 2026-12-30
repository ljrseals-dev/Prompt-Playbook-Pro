# Video Generation

## Technical explanation
Release notes advertise LTX-2.5 and MiniMax-H3; their exact task roles must be resolved from model cards and catalog. Backend source registers Unsloth-specific video routes separately from OpenAI-compatible video routes. Verify the exact schema before client implementation.

## Sources
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py

## Example
Capture OpenAPI for video create/status/cancel; generate only with approved model revision. Validate container, codec, dimensions, frame rate, duration, audio stream and synchronization.

## Failure conditions
Unsupported task/model, job timeout, cancellation race, missing audio, corrupt container, OOM.

## Security
Limit upload sizes and paths; do not fetch arbitrary remote URLs; enforce job and disk quotas.

## Acceptance
Real playable artifact and ffprobe-equivalent metadata plus measured resource use.