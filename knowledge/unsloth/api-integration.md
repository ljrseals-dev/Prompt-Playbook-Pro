# API Integration

## Technical explanation
Studio registers OpenAI-compatible `/v1` routers and Unsloth-specific `/api/inference` routers. Backend comments explicitly distinguish proprietary video routes from the OpenAI-compatible prefix. Capture the live OpenAPI schema from the pinned server; do not invent endpoint payloads.

## Sources
- https://github.com/unslothai/unsloth/blob/main/studio/backend/main.py
- https://github.com/unslothai/unsloth/blob/main/studio/MCP.md
- https://unsloth.ai/docs/basics/api

## Example
The official MCP guide describes status, model list/load/unload, plan_load, download_model, get_job, list_media, voices, training, export and cancel. MCP is a separate interface, not proof of HTTP route parity.

## Failure conditions
Version/schema drift, 401/403, 404, timeout, job state unknown, malformed response.

## Security
Loopback by default, API key where required, strict upload limits, no implicit filesystem path trust.

## Acceptance
Schema-derived client, contract tests for each used route, auth and failure-path coverage.