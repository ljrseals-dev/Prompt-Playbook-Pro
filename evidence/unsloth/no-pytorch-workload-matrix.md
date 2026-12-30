# No-PyTorch Workload Matrix

**Pinned source:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Inspection:** source and test inventory only; no installation, model download or workload execution.

## Important source discrepancy

Two pinned upstream files use different scopes:

- `README.md` describes `UNSLOTH_NO_TORCH=1` as a light install and advertises GGUF, images, speech and documents, plus MLX models on Apple Silicon; training requires the full install.
- `studio/backend/requirements/no-torch-runtime.txt` begins: “Runtime dependencies for no-torch (GGUF-only) mode.” It is installed with `--no-deps` to avoid pulling torch through packages such as accelerate, peft, trl and sentence-transformers.

The installer also contains an Apple Silicon MLX stack step, with source tests asserting that this step runs for no-torch installs. The no-torch requirements file comments on MLX-only dependencies and a separate Diffusers pin. This means the runtime is more nuanced than a single universal GGUF-only label, but it does not prove every README-listed media operation works without PyTorch.

**Resolution:** preserve both source statements and require per-platform/per-workload execution. Do not advertise all Creative Studio functions as PyTorch-free.

## Workload matrix

| Workload | Pinned source evidence | Current conclusion |
|---|---|---|
| GGUF chat | README no-torch profile; dedicated no-torch requirements; llama.cpp backend selector | Intended supported path; no inference run by this audit |
| Apple Silicon MLX chat | README names MLX; installer MLX step and `test_no_torch_installs_mlx_stack.py`; MLX dependencies in no-torch requirements | Installer/source support confirmed; actual model load/generation NOT RUN |
| Image generation/editing | README advertises images; Diffusers/MLX-related install logic and Pillow-cap test exist; image catalog includes GGUF companions | Candidate paths differ by model/platform; no image generation proof under no-torch |
| Video | Catalog lists torch-free companion byte estimates for selected models; separate video route and worker stack | Companion artifact size does not prove the complete video pipeline is torch-free; NOT VERIFIED |
| Audio/TTS | README advertises speech; audio.cpp is a separate optional runtime and audio API routes exist | audio.cpp may avoid Python torch, but no no-torch Studio TTS run or complete dependency trace exists |
| ASR/transcription | Audio.cpp and Whisper-related paths exist; no-torch profile includes HF dependencies | Engine/model-specific; no no-torch transcription run |
| Music/stem separation | audio.cpp tool/workflow surface includes music and separation task types | Engine-specific; no no-torch separation run |
| Documents/RAG | No-torch requirements include document parsing and RAG-related dependencies | Python package availability is source-confirmed; complete document/RAG feature execution NOT RUN |
| Training/fine-tuning | README states training needs full install; pyproject has training extras | Full training requires PyTorch; excluded from no-torch profile |
| Desktop/backend startup | `tests/python/test_studio_import_no_torch.py`, Windows no-torch setup tests, and installer paths exist | Source test coverage exists; these tests were not executed here |
| API | FastAPI route registration and no-torch import tests exist | Route-specific import/invocation compatibility NOT RUN |

## Relevant pinned test inventory (source exists; not executed here)

- `tests/python/test_studio_import_no_torch.py`
- `tests/python/test_windows_no_torch_setup.py`
- `tests/python/test_e2e_no_torch_sandbox.py`
- `tests/studio/install/test_no_torch_installs_mlx_stack.py`
- `tests/studio/install/test_no_torch_pillow_mlx_cap.py`
- `tests/studio/install/test_no_torch_cuda_runtime_wheels.py`
- `tests/studio/install/test_no_torch_runtime_hf_xet.py`
- `studio/backend/tests/test_mlx_autorepair_no_torch_optout.py`

A source test's existence is not a passing test result. This audit did not run any of them.

## Required proof protocol

For every OS/architecture and workload:

1. Use a clean, disposable environment built only from an approved, pinned installer profile.
2. Capture installed distributions and lock/requirements inputs; assert no torch, torchvision, torchaudio or libtorch artifacts are installed or loaded.
3. Capture import traces, child processes, loaded shared libraries and network requests during startup and operation.
4. Load one approved, immutable model revision; run a bounded synthetic task; capture memory and output provenance.
5. Repeat after network isolation to prove offline behavior.
6. Record a separate result for GGUF, MLX, image, video, audio/TTS, ASR, music/separation, documents, desktop startup and API operations.

**Current verdict:** SOURCE-CONFIRMED that upstream provides a no-PyTorch install path and dedicated source tests. No per-workload runtime results are VERIFIED by this work order.
