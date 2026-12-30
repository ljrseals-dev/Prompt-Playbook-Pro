# No-PyTorch Workload Matrix

**Pinned source:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**State:** documentation/source analysis only. No installation or workload execution performed.

## Evidence interpretation

The upstream README describes `UNSLOTH_NO_TORCH=1` as a lightweight installation path and names GGUF, images, speech/documents and Apple Silicon MLX among supported areas. The package metadata declares Studio dependencies and separate optional extras; the model catalog also contains torch-free companions for selected video models. These are separate claims and must not be collapsed into “the whole Studio is PyTorch-free.”

The source tree includes a no-torch GGUF smoke path which downloads a public GGUF, while the Studio contract suite has a separate CPU-PyTorch setup. Those test profiles are not evidence that every Studio subsystem works without PyTorch.

## Workload disposition

| Workload | Source-level evidence | PyTorch-free conclusion |
|---|---|---|
| GGUF chat | README describes no-torch profile; llama.cpp backend selection is documented; GGUF optional dependency exists | Intended lightweight path; exact runtime and model compatibility NOT RUN |
| Image generation/editing | README makes a broad image claim; image catalog lists Diffusers and GGUF companion assets for some models | Per-model and per-pipeline dependency graph unresolved; NOT VERIFIED |
| Video | Catalog lists torch-free companion byte estimates for selected Wan/LTX variants | Does not prove complete pipeline, codecs, scheduler or postprocessing are torch-free; NOT VERIFIED |
| Audio generation/TTS | README describes speech/audio support and optional audio.cpp setup | audio.cpp path may be separate from Python/PyTorch; exact Studio integration NOT RUN |
| ASR/transcription | Product docs identify speech-to-text and audio runtime options | Per-model engine and dependency closure NOT RUN |
| Music/stem separation | Audio catalog supports task classes including music/separation | Engine/model-specific; NOT VERIFIED |
| Training/fine-tuning | README and package extras describe training stack | Full training requires PyTorch; do not classify as torch-free |
| Desktop startup | Desktop bundles/launches backend; package profile may install optional components | Startup with no torch installed NOT RUN |
| API functionality | FastAPI/Studio API has dependencies beyond torch; individual routes may import workload modules lazily | Route-by-route startup and invocation NOT RUN |

## Acceptance method

For each workload, use a clean disposable environment with network access disabled after approved artifact staging. Capture installed distributions, import graph, child processes, loaded shared libraries, model/runtime files and API trace. Assert that no torch package, libtorch shared object or hidden torch subprocess is loaded. Run the operation and inspect failures, not only startup.

A package list alone is insufficient: lazy imports and subprocess workers must be observed. A GGUF success cannot certify image, audio, video, training, desktop or API parity.

**Current result:** SOURCE-CONFIRMED that the project documents a no-PyTorch profile; actual per-workload results are NOT RUN.
