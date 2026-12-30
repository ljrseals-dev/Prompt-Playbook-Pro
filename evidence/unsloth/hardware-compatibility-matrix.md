# Unsloth Hardware and Platform Compatibility Matrix

Baseline: v0.1.944-beta, source commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6. Upstream claims and package markers inventoried; host validation NOT RUN.

| Platform / hardware | Upstream evidence | Scope and limits | State |
|---|---|---|---|
| Linux x86_64 CPU | README documents CPU and llama.cpp CPU backend | GGUF chat plausible; image/video may be impractical or unsupported by specific pipelines | DOC-CLAIM; NOT RUN |
| Linux NVIDIA CUDA | README/package and runtime sources; release notes cite Wan 2.2 5B on two 16 GB NVIDIA GPUs | Driver, CUDA, model and VRAM requirements are per pipeline | DOC-CLAIM; NOT RUN |
| Linux AMD ROCm | README documents AMD; backend has ROCm-specific handling | GPU generation, runtime and model dependent | DOC-CLAIM; NOT RUN |
| Linux AMD Vulkan | README documents Vulkan llama.cpp backend and RDNA4 GGUF option | This is a GGUF/llama.cpp selector, not a universal media backend | DOC-CLAIM; NOT RUN |
| Linux Intel GPU | README claims Intel GPU support | Device generations, acceleration path and workload support require proof | UNVERIFIED per workload |
| Windows x64 | README provides native installer and Core install instructions | Desktop and Core dependency matrices differ | DOC-CLAIM; NOT RUN |
| Windows ARM64 | Release includes Windows ARM64 installer; package has ARM64-specific markers | Artifact availability does not establish CUDA or feature parity | Artifact listed; runtime NOT RUN |
| macOS Apple Silicon | README lists macOS and MLX in lightweight profile; release includes Mac DMG and ARM64 app archive | MLX is Apple-Silicon-specific; media tasks need separate tests | DOC-CLAIM; NOT RUN |
| macOS Intel | Package metadata has Intel-specific constraints | Do not assume MLX or Apple Silicon parity | UNVERIFIED |
| Linux ARM64 | Release includes Ubuntu ARM64 .deb; package metadata includes ARM64-specific markers | Binary availability does not prove every accelerator/model works | Artifact listed; runtime NOT RUN |
| WSL | README lists WSL | GPU passthrough, audio, GUI and video pipelines need tests | DOC-CLAIM; NOT RUN |
| Multi-GPU | README advertises multi-GPU; release notes cite two 16 GB NVIDIA GPUs for Wan 2.2 5B | Do not extrapolate to other models/vendors/tasks | DOC-CLAIM; NOT RUN |

## Five independent profiles

1. Lightweight inference: no-PyTorch installer profile; GGUF chat and only those media models explicitly supported by pinned runtime.
2. Image/video: diffusion/video dependencies, model weights, accelerator stack and offload requirements measured separately.
3. Audio/voice: audio.cpp or another explicitly selected runtime; codec, sample rate, accelerator and voice model verified separately.
4. Full training: full PyTorch/training stack and training-specific memory requirements.
5. Developer/integration test: source checkout, pinned Python/toolchain, mock contracts and at least one real runtime smoke test.

Capture OS/kernel, architecture, CPU, RAM, GPU/VRAM, driver, CUDA/ROCm/Vulkan/Metal, Python, storage, filesystem, container/WSL and thermal/power constraints.

CPU support means a CPU backend exists for a named workload; it does not imply practical image/video throughput. Model weight size is not peak VRAM. No minimum hardware claim without host-specific test and telemetry.


## Runtime selector clarification

Pinned README documents llama.cpp backends `cpu`, `cuda`, `rocm`, `vulkan` and `auto`. These are GGUF/llama.cpp selectors, not universal media backends. It separately documents an RDNA4 Vulkan override for selected AMD GPUs. Apple Silicon MLX is a separate runtime path. Audio.cpp is a separate optional audio runtime. The full training and selected diffusion paths use PyTorch dependencies. None of these selector claims is a hardware benchmark or proof of per-model support.

See [runtime compatibility report](runtime-compatibility-report.md) and [no-PyTorch workload matrix](no-pytorch-workload-matrix.md). The host-specific matrix remains BLOCKED until the target machine profile is supplied; all runtime execution is NOT RUN.
