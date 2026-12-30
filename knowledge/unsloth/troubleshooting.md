# Troubleshooting and Known Limitations

## Technical explanation
Classify faults by installation, model discovery, backend selection, load planning, runtime initialization, API auth, job lifecycle, media codec, hardware memory and artifact validation. Never assume the UI message identifies the root cause.

## Sources
- https://github.com/unslothai/unsloth/issues
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/MCP.md

## Example
Collect pinned app version, OS/architecture, backend, model ID/revision, relevant logs, request ID and resource telemetry. Redact API keys and private prompts.

## Failure conditions
Insufficient evidence, stale source reference, non-reproducible issue, unredacted secrets.

## Security
Logs must not leak credentials, private creative assets or personal voice samples.

## Acceptance
Each known issue links to an upstream issue/commit and a reproduction status; unresolved items remain visible.