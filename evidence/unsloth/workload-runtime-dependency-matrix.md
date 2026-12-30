# Workload Runtime and Dependency Matrix

**Pinned sources:** README.md, `pyproject.toml`, `studio/backend/requirements/no-torch-runtime.txt`, `studio/backend/main.py`, `studio/backend/assets/media-models.json` at `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`.  
**State:** source analysis only; all workload execution NOT RUN.

## Critical interpretation

The README describes `UNSLOTH_NO_TORCH=1` as a lightweight path and advertises GGUF, images, speech/documents and Apple Silicon MLX. The pinned dependency file explicitly labels itself “no-torch (GGUF-only) mode”; it is installed with `--no-deps`. The installer has a separate MLX dependency step. This is a real scope discrepancy, not evidence that every workload runs without PyTorch. `pyproject.toml` also contains PyTorch-related base/optional dependency declarations and multiple training/accelerator extras. The exact installer-selected dependency graph must be captured for each OS/profile.

| Workload/backend | Runtime and dependency evidence | PyTorch status | Native runtime / accelerator | OS and architecture evidence | Execution |
|---|---|---|---|---|---|
| GGUF chat, CPU | GGUF-only requirements; llama.cpp backend selector | Intended no-torch path; verify installed and loaded modules | llama.cpp CPU backend; CPU instruction support matters | Product README names Windows/Linux/WSL/macOS; per-arch qualification absent | NOT RUN |
| GGUF chat, CUDA | llama.cpp backend selector includes CUDA; model and backend must match | Intended separate no-torch GGUF path; do not infer from selector alone | llama.cpp CUDA build, NVIDIA driver/runtime | Exact OS/GPU combinations not established by generic README | NOT RUN |
| GGUF chat, ROCm | Selector includes ROCm | Intended separate no-torch GGUF path; verify actual native libraries | llama.cpp ROCm/HIP stack and compatible AMD GPU/driver | Platform matrix not established for every OS/arch | NOT RUN |
| GGUF chat, Vulkan | Selector includes Vulkan; source notes backend choice is GGUF-specific | Intended separate no-torch GGUF path | llama.cpp Vulkan loader/driver/GPU | Product claims Vulkan support; exact device matrix unverified | NOT RUN |
| Apple Silicon MLX chat | README and installer MLX step; MLX dependencies in no-torch requirements | Source indicates MLX path can be installed separately; successful model inference not proven | MLX / MLX-LM; Apple Silicon | macOS arm64 path is source-indicated; exact models unverified | NOT RUN |
| Image generation/edit | README/catalog, Diffusers-related dependencies and separate image workflows | Model/path-specific; PyTorch likely for Diffusers paths; do not generalize from GGUF companion | Diffusers/PyTorch or explicitly identified alternative backend | OS/arch compatibility is model and dependency-specific | NOT RUN |
| Video generation | Studio video worker/routes; catalog includes Diffusers and GGUF companion artifacts | Not established as PyTorch-free; GGUF companion byte count is not proof | Model-specific pipeline, native libraries and accelerator | Exact per-model OS/arch support not established | NOT RUN |
| Audio generation/TTS | Audio tools, MCP `generate_audio`; optional audio.cpp path | Audio.cpp may be native and torch-independent; Studio TTS stack must be traced per model | audio.cpp or model-specific Python engine | Exact OS/arch support must be pinned per engine | NOT RUN |
| ASR/transcription | Audio API routes, Whisper/ASR paths, audio.cpp option | Engine/model-specific; no blanket no-torch claim | audio.cpp or Python/torch-backed engine | Model and native build-specific | NOT RUN |
| Music/stem separation | MCP audio operation documentation | Engine-specific; PyTorch dependency not proven absent | Audio engine and task model-specific | Unknown without exact model/runtime | NOT RUN |
| Documents/RAG | No-torch requirements include document/RAG-related Python packages | Package metadata alone does not prove complete application path avoids torch | Python parsing/vector/search dependencies; optional native index | OS support depends on wheels/native libraries | NOT RUN |
| Training/fine-tuning | README says full install; pyproject training/accelerator extras | PyTorch required for documented Unsloth training path | CUDA/ROCm and training stack as supported | Exact versions and platform combinations must be qualified | NOT RUN |

## Platform evidence categories

- **SOURCE-CONFIRMED:** exact pinned source contains a selector, dependency or code path.
- **UPSTREAM-DOCUMENTED:** upstream product docs claim a platform/workload, without local verification.
- **COMMUNITY-REPORTED:** third-party report, not acceptance evidence.
- **LOCALLY VERIFIED:** approved host run with full evidence envelope.
- **UNSUPPORTED / UNKNOWN:** no evidence or explicit incompatibility.

The pinned README lists Windows, Linux, WSL and macOS at product level and lists Desktop assets for Windows x64/ARM64, Ubuntu deb, Ubuntu ARM64 deb, Linux AppImage and macOS. These statements do not prove all workload/runtime combinations on each architecture. No unsupported matrix cell may be inferred from a product-level badge.

## Decision

Do not market the whole application as PyTorch-free. A no-torch claim must be scoped to a named workload, model revision, OS/architecture, installer profile and measured runtime process. No dependencies were installed and no workload was executed.
