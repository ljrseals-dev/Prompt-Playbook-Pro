# No-PyTorch Claim Reconciliation

**Source pin:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Status:** SOURCE-CONFIRMED discrepancy; runtime proof NOT RUN.

## Findings

1. Pinned README describes `UNSLOTH_NO_TORCH=1` as a light install and names GGUF, images, speech/documents and Apple Silicon MLX among its supported areas. It states training requires the full install.
2. Pinned `studio/backend/requirements/no-torch-runtime.txt` begins “Runtime dependencies for no-torch (GGUF-only) mode” and is intended to be installed with `--no-deps` to prevent transitive PyTorch resolution.
3. The installer contains a separate MLX dependency-install path, and the pinned test inventory contains tests asserting that MLX stack setup occurs for no-torch installs. This is installer/test source evidence, not proof that every MLX or image operation runs without torch.
4. `pyproject.toml` contains core and optional dependencies, including PyTorch-related declarations, Diffusers, GGUF, Hugging Face no-torch extras and training/accelerator extras. The package metadata is not identical to the installer-selected environment.
5. The media catalog contains GGUF companions and “torch-free companion” byte estimates for selected models. A companion artifact does not establish the runtime dependency graph of the Studio pipeline, workers, post-processing or desktop shell.
6. Audio.cpp is a distinct native runtime candidate. Its presence does not prove every TTS, ASR, voice or music operation is torch-free.

## Corrected claim

The defensible statement is:

> Upstream source provides a lightweight/no-PyTorch installation path for selected workloads, prominently GGUF, and contains separate MLX/native-runtime paths. The README advertises a broader set of tasks, but the dependency file labels the no-torch runtime GGUF-only. Image, video, audio, transcription, documents and desktop behavior must be qualified individually by exact model, OS/architecture and runtime. Training uses the full PyTorch-oriented stack. No workload in this review was executed.

Do not say “Unsloth Creative Studio is PyTorch-free.”

## Required proof for a scoped claim

- Clean, approved environment and exact installer profile.
- Dependency lock/manifest and installed distribution inventory.
- Import tracing and loaded shared-library inventory before and during workload.
- Child process and runtime inventory.
- Immutable model repository revision and per-file SHA-256.
- Network trace, including proof of no hidden downloads where offline operation is claimed.
- Successful bounded operation and artifact validation.
- Separate result record per workload and OS/architecture.
- Explicit statement of excluded components and limitations.

## Workload conclusions

| Workload | Defensible conclusion |
|---|---|
| GGUF CPU/CUDA/ROCm/Vulkan | Dedicated no-torch path and llama.cpp backend selectors are source-confirmed; no runtime result |
| Apple Silicon MLX | Separate installer/dependency path source-confirmed; no inference result |
| Image | Product-level claim and multiple model workflows source-confirmed; no torch-free end-to-end result |
| Video | Model catalog includes GGUF companion data; complete pipeline dependency status unverified |
| Audio/TTS/ASR | Audio.cpp is a separate native candidate; per-model and Studio integration status unverified |
| Music/stem separation | Operation documented; complete no-torch dependency graph unverified |
| Documents/RAG | Dependencies listed; full no-torch execution unverified |
| Training/fine-tuning | Full install/PyTorch stack required per README |

## Evidence status

Source files were fetched at the exact pinned commit. The no-torch requirements file and media catalog were inspected. No install, model download, import test, process trace, inference, media generation, benchmark or hardware test was performed.
