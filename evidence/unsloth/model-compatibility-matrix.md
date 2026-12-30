# Unsloth Model and Capability Compatibility Matrix

Baseline: upstream commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6. Primary source: studio/backend/assets/media-models.json, schemaVersion 1, updated 2026-12-26. Source inventory only; no model weights downloaded or executed.

Sizes are catalog-reported download estimates converted to decimal GB, not measured installed footprint or peak RAM/VRAM.

| Workflow | Model repository / identifier | Catalog size and quantization | Catalog license note |
|---|---|---|---|
| Image | black-forest-labs/flux-3-image-klein | 20.31 GB full; 12.03 GB quantised. GGUF companion 4.617 GB; Q3_K_M 3.012 GB, Q4_K_M 3.667 GB, Q6_K 4.800 GB | Commercial use only under $5M yearly revenue |
| Image/edit | unsloth/Qwen-Image-2.1 | 33.13 GB full; 17.82 GB quantised. GGUF companion 6.983 GB; Q2_K 2.466 GB, Q4_K_M 4.200 GB, Q6_K 6.272 GB | Not for commercial use |
| Multi-image edit | MiniMaxAI/MiniMax-H3-Image | 135.29 GB full; 49.76 GB quantised. GGUF companion 20.555 GB; Q2_K 7.749 GB, Q3_K_M 10.422 GB, Q4_K_M 12.721 GB, Q6_K 16.596 GB | Not licensed in US, EU, UK or South Korea |
| Video text/image-to-video | Wan-AI/Wan2.2-TI2V-5B-Diffusers | 34.20 GB Diffusers; GGUF companion 14.202 GB; torch-free companion 7.452 GB; Q2_K 1.854 GB, Q4_K_M 3.433 GB | No license note in this catalog entry |
| Video | nvidia/Cosmos3-Edge / FP8 | FP8 6.344 GB; full 9.162 GB | No license note in this catalog entry |
| Video | nvidia/Cosmos3-Nano / FP8 | FP8 21.10 GB; full 35.00 GB | No license note in this catalog entry |
| Video with sound | Lightricks/LTX-2.5-Diffusers; GGUF companion unsloth/LTX-2.5-GGUF | GGUF companion 22.218 GB; torch-free companion 29.077 GB; Q2_K 8.459 GB, Q3_K_M 11.298 GB, Q4_K_M 13.585 GB | Commercial use only under $10M yearly revenue |

The catalog contains upstream default settings, e.g. Qwen-Image-2.1 25 steps, FLUX-3 Image Klein 16 steps, MiniMax-H3 Image 6 steps. These are not universal recommendations or measured quality/performance settings.

## Naming correction

Do not conflate MiniMax-H3, MiniMax-H3-Image and video models. Release notes mention “MiniMax-H3 & Image”; the pinned media catalog places MiniMax-H3-Image in image workflows. Video catalog examples include Wan 2.2, Cosmos3 Edge/Nano and LTX-2.5. Do not classify MiniMax-H3 as a video generator without model-card and pipeline evidence.

## Audio inventory

Pinned source contains a dynamic audio.cpp catalog. Its implementation recognizes task classes tts, music, asr and sep, and statuses supported, community, experimental, testing and wip. The catalog can be sourced from runtime model specifications and community repositories; it is not a fixed list.

Release notes name Kokoro and Qwen TTS / Qwen3-TTS. README says setup can install audio.cpp for speech, music and speech-to-text; installation is optional. PocketTTS was not confirmed in the inspected pinned release notes or static media catalog and remains UNVERIFIED.

## Chat and training

- GGUF chat: README documents llama.cpp backend selection and no-PyTorch profile. Exact compatibility depends on model architecture, quantization, template and backend.
- LoRA/QLoRA: training is a distinct full-install workload. No training run was executed.
- GGUF is not a universal runtime for diffusion, video, TTS or separation.

## Required per-model record

Pin official repository and immutable revision; full license; artifact names/sizes and recomputed SHA-256; quantization and companion files; runtime and driver dependencies; supported OS/device; measured RAM/VRAM; input/output schema; safety/consent conditions; real load/generate/unload evidence and telemetry.

Acceptance: catalog inventory SOURCE-VERIFIED; model licenses, revisions, hardware minimums, performance, quality and execution NOT RUN / NOT VERIFIED.

 
## Official model-card cross-check (mutable model-card refs; revisions not yet pinned)

- FLUX 3 Image Klein official card identifies the FLUX Kommunity License v1.0: non-commercial use plus a commercial-output exception for Qualifying Users under US$5M gross annualized revenue including affiliates. The license says commercial fine-tuning/distribution are not automatically permitted.
- Qwen-Image-2.1 official card points to the Qwen Research License Agreement, which defines non-commercial as research/evaluation and requires a separate commercial license.
- MiniMax-H3-Image official license excludes the US, EU, UK and Republic of Korea from the applicable territory and describes a separate-license path for those territories.
- LTX-2.5 official card describes video/audio generation from text, image and video inputs and commercial/production use at no cost under US$10M annual revenue; fine-tune transfer may require a paid license.
- Wan2.2-TI2V-5B-Diffusers official card identifies Apache-2.0.
- NVIDIA Cosmos3-Edge and Cosmos3-Nano cards identify OpenMDW1.1 and state commercial and non-commercial use, global deployment geography.
- Kokoro-82M official card identifies Apache-2.0 weights; its documented inference stack may include separately licensed code/dependencies.
- Qwen3-TTS-12Hz-1.7B-VoiceDesign official card identifies Apache-2.0. Exact Unsloth Studio audio catalog variant remains to be verified.

These model-card pages are currently read at their public main URLs. Before any download/use, pin immutable model revisions and retrieve license files at those revisions. Sources: https://huggingface.co/black-forest-labs/flux-3-image-klein ; https://huggingface.co/unsloth/Qwen-Image-2.1 ; https://huggingface.co/MiniMaxAI/MiniMax-H3-Image ; https://huggingface.co/Lightricks/LTX-2.5 ; https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers ; https://huggingface.co/nvidia/Cosmos3-Edge ; https://huggingface.co/nvidia/Cosmos3-Nano ; https://huggingface.co/hexgrad/Kokoro-82M ; https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
