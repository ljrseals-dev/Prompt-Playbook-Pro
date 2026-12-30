# Work Order — Image Capability Integration Study

Work order: PPP-UNSLOTH-IMAGE-INTEGRATION-001  
Status: SOURCE AUDIT — NO IMPLEMENTATION

## Pinned source observations

In studio/backend/routes/inference.py, image generation and model-management routes are attached to the Studio-specific router. The pinned backend mounts that router under /api/inference. Observed route families include image download planning, load/unload, generate, generation progress, cancel, queue, gallery and model discovery. Do not assume an OpenAI images endpoint exists merely because chat is OpenAI-compatible.

Pinned media-model catalog entries include FLUX 3 Image Klein, Qwen-Image-2.1 and MiniMax-H3-Image. Catalog size and license restrictions are recorded in evidence/unsloth/model-compatibility-matrix.md.

## Study tasks

- Extract exact image request/response schemas and required model-loading lifecycle from pinned source/OpenAPI.
- Inspect reference-image/edit/transform/extend/upscale workflows and input count/size constraints.
- Pin each model revision and full license.
- Confirm GGUF companion files and non-GGUF runtime dependencies independently.
- Determine seed, scheduler, steps, dimensions, precision, offload and cancellation behavior.
- Define artifact provenance and validation.

## Safety and acceptance

Keep user assets local. Validate MIME type, dimensions and size. Do not use generated imagery as scientific evidence. Do not download models or install runtime. Accept only after a schema-derived client produces a real image on an approved host, output decodes, SHA-256 is recorded, and resource telemetry is retained. Current status: NOT RUN.
