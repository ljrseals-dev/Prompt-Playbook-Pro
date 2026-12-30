# No-PyTorch verification program

**Pinned source:** unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6.  
**Execution:** NOT RUN. No runtime installed or workload launched.

## Source discrepancy to preserve

The README describes a lightweight install profile that skips PyTorch and advertises GGUF, selected image/speech/document workflows and Apple Silicon MLX. The pinned studio/backend/requirements/no-torch-runtime.txt identifies its profile as GGUF-only and is installed with no dependency resolution; the installer contains a separate MLX dependency step. pyproject.toml declares additional extras and workload dependencies. These facts do not prove that all Studio workloads are PyTorch-free or that optional packages are mandatory.

## Workload-specific qualification matrix

| Workload | Dependency and initialization evidence required | Runtime format / accelerator | Current state |
|---|---|---|---|
| GGUF CPU | no-torch requirements, llama.cpp import/build, loader initialization | GGUF; CPU feature flags | SOURCE-CONFIRMED path; NOT RUN |
| GGUF CUDA | backend selector, native llama.cpp CUDA build and driver linkage | GGUF; NVIDIA CUDA | SOURCE-CONFIRMED selector; NOT RUN |
| GGUF ROCm | backend selector, HIP/ROCm native libraries and supported device | GGUF; AMD ROCm | SOURCE-CONFIRMED selector; NOT RUN |
| GGUF Vulkan | backend selector, Vulkan loader and device support | GGUF; Vulkan | SOURCE-CONFIRMED selector; NOT RUN |
| Apple MLX | installer MLX step, MLX/MLX-LM dependency and model loader | MLX; Apple Silicon | SOURCE-CONFIRMED separate path; NOT RUN |
| Audio.cpp | build/import path, native library linkage, selected model format | audio.cpp; CPU or supported accelerator | INSUFFICIENT EVIDENCE |
| Image generation | Diffusers and model-specific imports, pipeline initialization | model-specific formats; accelerator varies | NOT RUN |
| Video generation | video route/worker imports, media codecs, model pipeline | model-specific; accelerator varies | NOT RUN |
| Speech generation | speech/TTS implementation imports and codec stack | model-specific; accelerator varies | NOT RUN |
| Transcription | ASR imports, audio decoder and model initialization | model-specific; accelerator varies | NOT RUN |
| Training/fine-tuning | training extras, torch/accelerator initialization | training checkpoints; CUDA/ROCm as supported | PyTorch required by documented full training path; NOT RUN |

## Required evidence per workload

Capture the selected installer manifest, dependency lock/requirements, import graph, runtime initialization code, model format, platform markers, native libraries, accelerator requirements and actual process module/library inventory. Optional extras must be labeled optional; an absent declaration does not prove a dependency is unnecessary. A GGUF companion artifact does not prove the primary workflow avoids PyTorch.

No packages were installed and no model was downloaded.
