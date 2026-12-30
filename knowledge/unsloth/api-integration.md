# API Integration

## Technical explanation

Pinned source baseline: commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6.

In studio/backend/main.py, inference_router is mounted under both /api/inference and /v1. inference_studio_router, video_router, video_openai_router, video_restyle_router, media_catalog_updates_router and audio_tools_router are mounted under /api/inference. video_openai_router is also mounted under /v1. Thus some video operations are OpenAI-compatible, while other Studio media endpoints are Unsloth-specific. Do not infer compatibility for the entire /api/inference surface.

### Source-observed route families

- OpenAI-compatible chat and inference: inference.py defines /chat/completions, /completions, /embeddings, /responses, /models, /load, /unload and /status; the router is mounted under /v1 and /api/inference.
- OpenAI-compatible video: video.py defines POST /videos, GET /videos, GET /videos/{video_id}, GET /videos/{video_id}/content and DELETE /videos/{video_id}; its openai_router is mounted under /v1 and /api/inference.
- Studio video: /video/download-plan, /video/load, /video/generate, /video/generate-progress, /video/queue, /video/generate/cancel, /video/status, /video/unload and gallery/export routes; mounted under /api/inference.
- Studio image: /images/download-plan, /images/load, /images/generate, /images/status, /images/load-progress, /images/generate-progress, /images/generate/cancel, /images/queue and gallery routes; mounted under /api/inference.
- Audio: inference.py defines /audio/generate, /audio/run, /audio/speech, /audio/transcriptions, /audio/translations, /audio/cancel, /audio/analyze, /audio/inputs, /audio/catalog, /audio/search and /audio/voices. The inference router is mounted under /v1 and /api/inference. audio_tools.py adds Studio audio format/options/gallery operations under /api/inference.
- Audio workflow identifiers in audio_workflows.py: speak, clone, edit, convert, music, separate and transcribe.

These are source-level route registrations and route decorators, not proof of successful runtime calls. The OpenAPI schema at /openapi.json must be retrieved from the exact pinned server before client generation.

## Sources

- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/routes/inference.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/routes/video.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/routes/audio_tools.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/core/inference/audio_workflows.py
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/MCP.md

## Failure conditions

Version/schema drift, auth failure, 404, timeout, unknown job state, malformed response, missing route, unsupported task/model pairing or runtime-specific validation error.

## Security

Loopback by default, API key where required, strict upload limits, no implicit filesystem path trust. MCP and computer-use capabilities are not required for ordinary provider integration and must remain disabled unless separately authorized.

## Acceptance

Schema-derived client, contract tests for every used route, auth and failure-path coverage, recorded server revision and OpenAPI digest. No request schema is accepted from assumptions.
