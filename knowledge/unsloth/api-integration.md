# API Integration

## Technical explanation

Pinned source: upstream commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6, studio/backend/main.py.

At source lines 2414–2425, Studio registers:
- inference_router at /api/inference and again at /v1
- inference_studio_router at /api/inference
- video_router, video_openai_router and video_restyle_router at /api/inference
- media_catalog_updates_router and audio_tools_router at /api/inference
- video_openai_router also at /v1
- openai_fine_tuning_router and systemone_router at /v1

The source comment states Unsloth-only video endpoints are not exposed on the OpenAI-compatible prefix. This does not mean all video is proprietary: an OpenAI-compatible video router is explicitly mounted at /v1 as well. Do not infer that the entire /api/inference surface is OpenAI-compatible.

Studio sets the OpenAPI path to /openapi.json (source around lines 1401–1406 and 1732). Obtain the schema from the exact pinned runtime and save its digest/version before generating a client.

## Sources

- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/MCP.md
- https://unsloth.ai/docs/basics/api

## Example

The official MCP guide describes status, model list/load/unload, plan_load, download_model, get_job, list_media, voices, training, export and cancel. MCP is a separate interface, not proof of HTTP route parity.

The pinned backend mounts audio_tools_router at /api/inference. The OpenAI-compatible inference router is mounted at /v1. Exact audio operation paths and payloads must be taken from route source/OpenAPI, not guessed from the README's general audio API claim.

## Failure conditions

Version/schema drift, 401/403, 404, timeout, job state unknown, malformed response, missing route or unsupported task/model pairing.

## Security

Loopback by default, API key where required, strict upload limits, no implicit filesystem path trust. MCP and computer-use capabilities are not required for ordinary provider integration and must remain disabled unless separately authorized.

## Acceptance

Schema-derived client, contract tests for every used route, auth and failure-path coverage, recorded server revision and OpenAPI digest. No request schema is accepted from assumptions.
