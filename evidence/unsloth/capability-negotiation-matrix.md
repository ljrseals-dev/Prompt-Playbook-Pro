# Capability Negotiation Matrix

**Contract:** Adapter Contract v1  
**Source pin:** `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Status:** SOURCE-CONFIRMED where stated; runtime capabilities UNVERIFIED.

| Capability family | Source evidence | Negotiation requirements | Current state |
|---|---|---|---|
| Health/readiness | `/api/health` registered | Response schema, service version, readiness semantics | SOURCE_CONFIRMED_UNTESTED |
| OpenAPI | `/openapi.json` configured | Raw schema digest, API version and security schemes | UNVERIFIED |
| Model inventory | `/api/models`, MCP `list_models` | Model kind, exact revision, file hashes, license, runtime and availability | SOURCE_CONFIRMED_UNTESTED |
| Model load/plan/unload | Inference routes and MCP model tools | Load plan, memory estimate, job state, unload completion | SOURCE_CONFIRMED_UNTESTED |
| Text inference | Studio inference router | Prompt schema, token/context limits, streaming, timeout | SOURCE_CONFIRMED_UNTESTED |
| Chat/completions | `/v1/chat/completions`, `/v1/completions`, responses | Captured schema and actual model/backend pairing | SOURCE_CONFIRMED_UNTESTED |
| Embeddings | `/v1/embeddings` route decorator | Dimension, normalization, model and input limits | SOURCE_CONFIRMED_UNTESTED |
| Image generation/edit | MCP tool and media catalog | HTTP schema or MCP schema, supported workflow, input image formats, output validation | UNVERIFIED |
| Video generation | Studio and OpenAI video route families | Create/status/progress/cancel schemas, queue, codecs, limits | SOURCE_CONFIRMED_UNTESTED |
| Audio/TTS | `/v1/audio/speech`, MCP `generate_audio` | Voice/model availability, consent, format, duration, sample rate | SOURCE_CONFIRMED_UNTESTED |
| Transcription/translation | `/v1/audio/transcriptions`, translations | Upload/raw-body schema, size limits, timestamps, language support | SOURCE_CONFIRMED_UNTESTED |
| Voice management | MCP `voices` | Per-user isolation, authorization, consent record and deletion semantics | UNVERIFIED |
| MCP tool discovery | `/mcp`, MCP docs/source | Owner enablement, caller key class, tool allowlist and schema | SOURCE_CONFIRMED_UNTESTED |
| Training/fine-tuning | MCP training tools and Core package | Full training runtime, dataset rights, resource limits and explicit approval | UNVERIFIED |
| Cancellation | MCP `cancel`; Studio video cancel route | Operation-specific cancellation semantics and terminal-state confirmation | SOURCE_CONFIRMED_UNTESTED |

## Negotiation decision rules

1. Discover server version and source revision before capability discovery.
2. Capture OpenAPI and MCP schemas; compute and retain schema digests.
3. Resolve each capability against model catalog, exact model revision and current loaded state.
4. Check license, territory, consent, runtime, accelerator and resource constraints independently.
5. Report `DISABLED`, `UNAVAILABLE`, `UNSUPPORTED` and `UNVERIFIED` distinctly.
6. Advertise `SUPPORTED_VERIFIED` only after an evidence-backed conformance test for that operation and model/runtime combination.
7. Fail closed on schema drift, unknown auth scope, mutable model revision or unknown cancellation behavior.

No runtime capability negotiation has been executed.
