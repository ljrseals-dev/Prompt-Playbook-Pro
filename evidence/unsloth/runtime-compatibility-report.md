# Runtime Compatibility Report

**Source pin:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Status:** SOURCE-CONFIRMED platform/backend selectors; all host execution and performance claims NOT RUN.

## Runtime families

| Runtime/backend | Source evidence | Workload scope | Limits / state |
|---|---|---|---|
| llama.cpp CPU | README selector `UNSLOTH_LLAMA_CPP_BACKEND=cpu`; GGUF runtime path | GGUF chat | CPU backend existence does not establish practical speed; NOT RUN |
| llama.cpp CUDA | README selector `cuda`; platform install matrix | GGUF chat | Driver/CUDA/GPU/model tuple must be verified; NOT RUN |
| llama.cpp ROCm | README selector `rocm`; AMD-specific install logic | GGUF chat | Exact GPU architecture and ROCm release required; NOT RUN |
| llama.cpp Vulkan | README selector `vulkan`; RDNA4 Vulkan override | GGUF chat | Not a universal image/video accelerator; NOT RUN |
| MLX | README no-torch profile includes Apple Silicon MLX; installer has MLX stack step | Apple Silicon model inference; image path needs model-specific proof | Apple Silicon only; exact model/task NOT RUN |
| PyTorch + CUDA | Core training and diffusion stack; many optional extras | Training and selected image/video/audio pipelines | Full dependency/driver matrix required; NOT RUN |
| PyTorch + ROCm | Platform-specific ROCm package selectors and hardware code | Supported AMD tasks where the exact pipeline is implemented | Per-architecture and per-task validation required; NOT RUN |
| audio.cpp | Optional separately installed native audio runtime; README describes CPU/CUDA/Vulkan/Metal selection | Speech, music, transcription and separation workflows | Engine/model/accelerator compatibility NOT RUN |
| External provider | Provider and OpenAI-compatible route support in backend | Provider-specific operations | Network/auth/license and data boundary must be separately approved |

## Platform evidence

| Platform | Source-confirmed evidence | Remaining acceptance |
|---|---|---|
| Windows x64 | Desktop installer and native setup paths; Windows-specific signed-library support | Installer, GPU backend, media, update and MCP tests NOT RUN |
| Windows ARM64 | Desktop ARM64 artifact and package markers exist | Per-model/accelerator parity NOT RUN |
| Linux x86_64 | Desktop/AppImage/deb and Studio install paths | Distro, kernel, driver, GPU and sandbox tests NOT RUN |
| Linux ARM64 | Ubuntu ARM64 desktop artifact and package markers | Runtime/model/accelerator matrix NOT RUN |
| macOS Apple Silicon | Desktop DMG and MLX stack support | Model/task generation, Metal/audio and updater tests NOT RUN |
| macOS Intel | Package has Intel-specific dependency markers | MLX and media parity NOT established |
| WSL | README documents WSL | GPU passthrough, GUI, audio, filesystem and sandbox tests NOT RUN |

## Resource and model sizing

The media catalog provides download-byte estimates for selected model files and quantized companions. These are not peak RAM, VRAM, disk or throughput measurements. Model loading may involve encoders, VAE, text encoders, schedulers, temporary tensors, caches and intermediate video frames. GGUF file size cannot be used as a direct VRAM requirement.

For each candidate, record:
- exact repository and immutable revision;
- per-file byte size and recomputed SHA-256;
- quantization, tokenizer, projector, VAE, text encoder and companion files;
- runtime and driver versions;
- free RAM/VRAM/disk before and during load/generation;
- offload placement, peak memory, latency, throughput and output validity;
- concurrency, cancellation and recovery behavior.

## Installation readiness

No host-specific recommendation is possible until the target machine's OS/build, CPU, RAM, GPU/VRAM, driver, accelerator runtime, Python, storage and intended workloads are recorded. Installation, package changes and model downloads remain BLOCKED — USER APPROVAL REQUIRED.

**Conclusion:** upstream advertises broad platform and accelerator coverage, but the actual compatibility unit is a tuple of OS + architecture + runtime + accelerator + model revision + operation. No universal compatibility or benchmark result is claimed.
