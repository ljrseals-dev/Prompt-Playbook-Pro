# Work Order — Video Capability Integration Study

Work order: PPP-UNSLOTH-VIDEO-INTEGRATION-001  
Status: SOURCE AUDIT — NO IMPLEMENTATION

## Pinned source observations

studio/backend/routes/video.py defines Studio video operations including download-plan, load, load-progress, connected-models, generate, generate-progress, queue, cancel, status, unload, gallery and export. It also defines an OpenAI-compatible router with POST /videos, GET /videos, GET /videos/{video_id}, GET /videos/{video_id}/content and DELETE /videos/{video_id}. The pinned main backend mounts this OpenAI video router under /v1 and also under /api/inference. Studio-specific video routes are under /api/inference.

The pinned media catalog includes Wan 2.2 TI2V 5B, Cosmos3 Edge/Nano and LTX-2.5; LTX-2.5 is labelled video with sound. These models are not interchangeable and have materially different download sizes.

## Study tasks

- Extract schemas, job state machine, queue behavior, cancellation and retry semantics.
- Verify text-to-video vs image-to-video input requirements.
- Establish actual audio stream behavior and synchronization for LTX-2.5.
- Validate output container, codec, dimensions, FPS, duration, frame count and audio stream.
- Record peak RAM/VRAM, load/generation/unload time and disk use per model.
- Verify model-card license, revisions and companion files.

## Safety and acceptance

No arbitrary remote URL ingestion. Limit uploads, job concurrency, storage and runtime. Do not infer sound from video metadata; probe actual streams and synchronization. No model downloads or installation. Accept only after real generation on approved hardware, playable artifact validation, media probe output, resource telemetry and provenance. Current status: NOT RUN.
