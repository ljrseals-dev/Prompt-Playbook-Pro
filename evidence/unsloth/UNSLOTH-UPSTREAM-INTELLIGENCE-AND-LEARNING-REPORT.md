# Unsloth Upstream Intelligence and Learning Report

**Work order:** `PPP-UNSLOTH-CREATIVE-STUDIO-LEARNING-INTEGRATION-001`  
**Repository:** `ljrseals-dev/Prompt-Playbook-Pro`  
**Upstream:** `unslothai/unsloth`  
**Research date:** 2026-12-30  
**Report status:** INITIAL SOURCE AUDIT — NOT RUNTIME VALIDATED

## 1. Executive findings

Unsloth is a multi-layer local AI product rather than a single model runtime. Upstream presents three principal user-facing forms:

1. **Unsloth Desktop** — native desktop distribution.
2. **Unsloth Studio** — local web UI and backend service.
3. **Unsloth Core** — code-oriented Python package for training/inference workflows.

The repository README also documents local model serving, agent/MCP integration, diffusion, video, audio, GGUF, MLX, and training. The current backend source registers both OpenAI-compatible `/v1` routes and Unsloth-specific `/api/inference` routes. The route registration explicitly comments that Unsloth-only video endpoints are not exposed on the OpenAI-compatible prefix. Therefore a generic OpenAI chat client is not a sufficient integration contract for every media workflow.

The release's lightweight installation is conditional: upstream documents `UNSLOTH_NO_TORCH=1` to skip PyTorch. The README says that this supports GGUF models, images, speech and documents, plus MLX models on Apple Silicon; training requires the full installation. This is a product packaging statement, not proof that every model pipeline or every GPU backend works without PyTorch.

**Decision:** proceed with source learning and a provider-independent adapter specification. Do not install or download models yet. Do not treat a chat API as a universal media API. Do not assume the named models share a runtime or license.

## 2. Release identity and provenance

| Field | Result |
|---|---|
| Tag | `v0.1.944-beta` |
| Release name | Unsloth Creative Studio |
| Short commit shown on release | `286bf61` |
| Full commit SHA | `286bf614d873407cbeff6c5cd54a4abe1c7eedd6` |
| Publication | 2026-12-30 |
| Commit signature | GitHub reports verified |
| GPG key ID | `B5690EEEBB952194` |
| Release channel | Beta |
| Source repository | https://github.com/unslothai/unsloth |

The full SHA was independently returned by GitHub commit search for the supplied short SHA. The release page states that the commit was created on GitHub and has a verified signature.

**Not yet established:** signed installer status, installer hashes, release asset byte sizes, reproducible build provenance, or a trusted checksum manifest for every desktop artifact. A verified Git commit is not equivalent to signed desktop binaries.

Release notes highlight Creative Studio image/video/audio workflows, MiniMax-H3 and Image, FLUX-3, Qwen-Image-2.1, LTX-2.5, Kokoro, Qwen TTS, a GGUF chat-template safety scanner, and on-demand PyTorch packaging. These are upstream claims to be decomposed into independently testable capabilities.

## 3. Repository and project baseline

GitHub repository metadata confirms:

- `ljrseals-dev/Prompt-Playbook-Pro` is public, default branch `main`.
- Observed Prompt-Playbook-Pro main SHA: `acc99ac372cc3d8c3daec0418fad2c89806c3d29`.
- The upstream `unslothai/unsloth` repository is public, default branch `main`.
- Prompt-Playbook-Pro README describes a dependency-free browser application. The Unsloth learning material is being added as documentation/work orders, not as a runtime dependency of the app.

Existing Prompt-Playbook-Pro open PRs were inspected before creating this branch. Existing work was left untouched. New work is isolated on `ppp/unsloth-upstream-research`.

## 4. Product architecture — source-grounded initial model

The architecture should be understood as separable layers:

```text
Desktop shell / Studio web frontend
              |
        Studio backend
              |
    Provider and task routing
       /       |        \
   Chat      Media     Training
    |       / | \         |
 llama.cpp  image video audio  training stack
    |        |    |    |
 GGUF/MLX  diffusion / media engines
              |
       Model/artifact storage
```

This is a conceptual decomposition, not a claim that every pipeline shares a process or dependency set.

### Source observations

- `pyproject.toml` declares the Python package as Apache-2.0 and defines a `studio` optional dependency group separately from base dependencies.
- `pyproject.toml` defines optional extras including `gguf`, `torchao`, `triton`, and `huggingfacenotorch`. The existence of an extra does not prove that a given model can run with it alone.
- The README distinguishes Desktop, Studio and Core installation.
- The backend `studio/backend/main.py` registers `/v1` inference and video routers and separate `/api/inference` routers. It comments that Unsloth-specific text-to-video endpoints are not exposed on the `/v1` OpenAI-compatible prefix.
- The backend exposes OpenAPI schema/docs routes when enabled.
- Official `studio/MCP.md` documents tools for status, model inventory, load/unload, load planning, downloads, jobs, media history, voice management, training, export and cancellation.

### Integration consequence

Implement capability discovery rather than endpoint guessing. A provider adapter must discover server version, advertised model kinds, available workflows, and route support. Chat, image, video, speech, transcription, music, training and voice cloning must have separate capability contracts.

## 5. Installation profiles and PyTorch boundary

Upstream documents:

- `UNSLOTH_NO_TORCH=1` to skip PyTorch during Studio installation.
- This is described as a lightweight profile for GGUF, images, speech and documents, with MLX models on Apple Silicon.
- Training requires the full installation.
- `UNSLOTH_LLAMA_CPP_BACKEND` selects `vulkan`, `cpu`, `cuda`, `rocm` or `auto` for GGUF chat. This is a llama.cpp backend selector, not a universal selector for diffusion/video/audio.
- The README documents Linux, Windows, WSL and macOS at the product level, and separate install paths and caveats.
- Core installation uses a Python environment and GPU-specific dependency selection. `pyproject.toml` contains optional and platform-marked dependency groups.

| Profile | Intended scope | Current evidence state |
|---|---|---|
| Lightweight inference | GGUF chat and selected media tasks without PyTorch | DOC-CLAIM; NOT RUN |
| Image/video | Diffusion/media pipelines | DOC-CLAIM; per-model runtime audit required |
| Audio/voice | Speech, transcription and audio generation | DOC-CLAIM; model/runtime audit required |
| Full training | LoRA/QLoRA and supported training tasks | DOC-CLAIM; full dependency stack required |
| Developer/test | Source, tests, tooling, GPU backend | NOT RUN |

Do not run the installer in this work order until a separate installation approval names the host, install destination, network policy, and acceptable dependency footprint.

## 6. API and agent interfaces

Source-backed route families include:

| Interface | Evidence | Integration interpretation |
|---|---|---|
| `/v1` | Backend registers inference and video OpenAI-compatible routers | Inspect generated OpenAPI and each route schema; do not infer full feature parity |
| `/api/inference` | Backend registers inference, studio-specific, video and restyle routers | Unsloth-specific API surface; version and schema must be pinned |
| `/v1/audio/*` | Official MCP/API documentation and backend body-limit paths identify speech/transcription routes | Verify per-operation request schema and auth |
| `/v1/videos` | Backend explicitly lists multipart upload path and video router | Verify create/retrieve/cancel semantics and response contract |
| `/mcp` | Backend registers MCP middleware and Studio MCP tools are documented | Optional agent interface; tool permissions must be constrained |

The official MCP guide describes model listing, model load/unload, load planning, model download jobs, job status, media listing, voice CRUD, training, export and cancellation. It also describes upload limits and local-path restrictions. MCP tool support is not a substitute for a stable application API.

**API schema acceptance:** retrieve the actual OpenAPI JSON from a pinned runtime; save it with the server version; derive generated clients from that schema; test every used request/response pair. No unverified endpoint or request body is permitted in the adapter.

## 7. Model/capability inventory — initial disposition

The release page advertises the following names. The exact model repository, revision, license, quantization, task and minimum hardware still need individual verification.

| User-supplied capability name | Initial disposition | Required follow-up |
|---|---|---|
| MiniMax-H3 | Name appears in release notes, but its exact role must be resolved; do not presume it is the video generator | Identify model card, task, runtime and revision |
| LTX-2.5 | Release-highlighted video model | Verify official model repo, audio/video outputs, pipeline, VRAM |
| FLUX 3 / FLUX-3 | Release-highlighted image model | Resolve exact family/version and model license |
| Qwen-Image-2.1 | Release-highlighted image generation/editing model | Verify model source, editing modes, quantization and VRAM |
| PocketTTS | Not confirmed by inspected release excerpt | Search upstream source/catalog and identify exact revision |
| Kokoro | Release-highlighted speech model | Verify model variant, voice/license, engine and output |
| Qwen3-TTS / Qwen TTS | Release uses Qwen TTS wording | Resolve exact model revision and authorized voice-cloning behavior |
| Music stem separation | Release announces music/stem workflows | Identify actual engine/model, stems, supported formats and licenses |
| GGUF chat models | README and lightweight installer docs describe GGUF | Verify model compatibility, template scanner and backend |
| LoRA/QLoRA | Core package and training docs describe fine-tuning | Verify model/task-specific training matrix and full stack |

No model license is inferred from the Unsloth application license.

## 8. Security findings and required controls

Upstream release notes identify a GGUF chat-template scanner. Treat this as one defense, not a complete model sandbox or a proof of safety.

The README documents browser/computer-use, file editing, server-side tools, LAN access and remote HTTPS deployment. The README cautions that server-side tools are enabled by default and recommends care when exposing Studio. It documents password setup and trusted-proxy configuration.

Our integration defaults must be stricter than a convenience deployment:

1. Bind loopback only.
2. Never expose LAN/public access by default.
3. Require explicit approval for network exposure.
4. Require authentication and test it for every used endpoint.
5. Restrict filesystem access to explicit staging/output directories.
6. Enforce upload, output, disk, memory, concurrency and time limits.
7. Disable command execution, browser/computer-use and remote tools unless independently approved.
8. Treat prompts, model metadata, templates, media and tool outputs as untrusted.
9. Record model source, revision, file hashes, license status, runtime, and generation parameters.
10. Require documented consent and rights for source voices; prohibit unauthorized impersonation.
11. Do not equate hash match with trustworthiness.
12. Do not show a green verification state without a corresponding evidence record.

## 9. Hardware compatibility — current evidence limits

Upstream advertises NVIDIA, AMD, Intel, CPU, Vulkan, multi-GPU, Windows, Linux, WSL and macOS support at product level. The README also contains platform-specific installation caveats. This is not enough to certify every model on every backend.

| Platform/backend | Initial status | What must be tested |
|---|---|---|
| Linux x86_64 CPU | Documented product/runtime options | Chat and each CPU-capable media model separately |
| Linux NVIDIA CUDA | Documented | Driver/CUDA/PyTorch compatibility and per-model VRAM |
| Linux AMD ROCm | Documented separately | Supported GPU/ROCm combinations, runtime build and models |
| Vulkan | Documented for llama.cpp GGUF backend; media support is distinct | Backend/model support and measured performance |
| Intel GPU | Product-level claim and separate guides | Exact GPU generation, driver, backend and workload |
| Windows x64 | Documented | Installer, security controls, memory/pagefile and model tests |
| Windows ARM64 | Desktop package documented; Core limitations exist | Native support per model/runtime |
| macOS Apple Silicon | README documents MLX; Studio/desktop advertised | MLX vs PyTorch pipeline boundaries and per-model support |
| Linux ARM64 | Some install/package paths documented | Native wheel/backend availability and workload support |
| Multi-GPU | Product-level claim | Per-pipeline device placement, sharding and scaling |

CPU support must never be presented as practical video generation without measured duration, memory and throughput.

## 10. Required learning curriculum

Every lesson must contain a technical explanation, pinned source references, a verified example or explicit NOT RUN label, failure conditions, security implications and acceptance criteria.

| Lesson | Core competency | Acceptance evidence |
|---|---|---|
| Installation | Isolated profiles, dependency lock and rollback | Reproducible install logs and package inventory |
| Runtime initialization | Detect backend, version, health and process lifecycle | Startup/health/unload tests |
| GGUF | Discover, verify, inspect templates, load/unload | Hash manifest and real inference transcript |
| Image | Select image pipeline and schema | Real image, parameters and integrity hash |
| Video | Select video pipeline, queue and poll jobs | Validated video metadata and audio sync |
| Audio | TTS, STT, generation and file handling | Real audio and format/provenance checks |
| Voice cloning | Consent, source provenance and access control | Authorized fixture only; refusal tests |
| Music | Stem engine and alignment | Licensed fixture and stem quality report |
| Hardware | Runtime/model/backend compatibility | Host inventory and reproducible benchmarks |
| API/MCP | Schema-driven client and job lifecycle | Contract tests against local server |
| Security | Sandbox, auth, path/network/resource boundaries | Adversarial tests with no unauthorized side effects |
| Licensing | Application/model/voice/dataset/output rights | Per-artifact license and attribution record |

## 11. Work-order sequence

1. **M1 — Learn:** finish upstream inventory and curriculum.
2. **M2 — Understand:** inspect source modules and derive architecture/API/security details.
3. **M3 — Reproduce:** only after installation authorization; install and run small test fixtures.
4. **M4 — Build:** implement an optional provider-neutral adapter with contract tests.
5. **M5 — Evaluate:** produce separate Lux, Filmtool, 5-Senses Hearings and Cryptnode assessments.
6. **M6 — Integrate:** only after each project assessment is approved.
7. **M7 — Verify:** run security, regression and performance gates.
8. **M8 — Report:** publish final evidence ledger and PR/CI state.

## 12. Current evidence ledger

| Item | State | Evidence |
|---|---|---|
| Prompt-Playbook-Pro repository identity/default branch | SOURCE-VERIFIED | GitHub repository metadata |
| Prompt-Playbook-Pro main baseline | SOURCE-VERIFIED | `acc99ac372cc3d8c3daec0418fad2c89806c3d29` |
| Upstream repository identity/default branch | SOURCE-VERIFIED | GitHub repository metadata |
| v0.1.944-beta tag and release date | SOURCE-VERIFIED | Official release page |
| Full release commit SHA | SOURCE-VERIFIED | GitHub commit search |
| Commit signature | SOURCE-VERIFIED | GitHub reports verified |
| Unsloth app/package license | SOURCE-VERIFIED | upstream `pyproject.toml` says Apache-2.0 |
| Lightweight no-PyTorch install claim | DOC-CLAIM | upstream README |
| API route families | SOURCE-VERIFIED | upstream `studio/backend/main.py` |
| MCP lifecycle tools | DOC-CLAIM | upstream `studio/MCP.md` |
| Desktop artifact hashes | NOT VERIFIED | no checksum evidence recorded |
| Installer signatures | NOT VERIFIED | not inspected |
| Install/download size/time | NOT RUN | no installation authorized |
| GGUF inference | NOT RUN | no runtime/model download |
| Image/video/audio generation | NOT RUN | no runtime/model download |
| Security adversarial tests | NOT RUN | no local server |
| Performance benchmarks | NOT RUN | no hardware run |

## 13. Blockers and unresolved questions

- Need release asset inventory, exact asset sizes and verifiable hashes.
- Need verify installer signing per platform; GitHub's commit signature is not an installer signature.
- Need inspect the pinned release source rather than relying only on mutable `main`.
- Need exact model IDs/revisions/licenses for all advertised media models.
- Need inspect the current OpenAPI schema and route modules to record request/response contracts.
- Need establish actual GPU/CPU hardware and OS before selecting test matrix.
- Need determine whether the intended Unsloth Studio instance is local-only or LAN-enabled; default recommendation is loopback.
- Need confirm whether PocketTTS is present in the pinned release or a separately installed integration.
- Need identify the music stem-separation implementation and its model/license provenance.

## 14. Sources

Primary:
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth/commit/286bf614d873407cbeff6c5cd54a4abe1c7eedd6
- https://github.com/unslothai/unsloth/blob/main/pyproject.toml
- https://github.com/unslothai/unsloth/blob/main/studio/backend/main.py
- https://github.com/unslothai/unsloth/blob/main/studio/MCP.md
- https://unsloth.ai/docs/basics/api
- https://unsloth.ai/docs/get-started/install/docker

Research citations:
- Official release notes: https://github.com/unslothai/unsloth/releases
- Lightweight install/backend selector: upstream README
- Backend route registration and OpenAPI: upstream `studio/backend/main.py`
- MCP lifecycle and file transfer constraints: upstream `studio/MCP.md`

**Final status:** MILESTONE 1 IN PROGRESS. This report is a source-grounded initial audit, not proof of installation, inference, media generation, security, or performance.

 
## 10. Pinned-source deepening — release and artifact evidence

GitHub release API confirms tag v0.1.944-beta, publication 2026-12-30T13:15:14Z, release name “Meet Unsloth Creative Studio”, prerelease=false, draft=false and immutable=false. The tag target and commit API both identify 286bf614d873407cbeff6c5cd54a4abe1c7eedd6. GitHub reports the commit signature verified=true, reason=valid. The release API exposes SHA-256 digests and byte sizes for nine assets (latest.json plus eight platform installers); see release-verification.md for the complete table.

GitHub-provided asset digests have not been recomputed from downloaded bytes, and desktop binary signatures have not been checked. No release asset was downloaded. Do not call the installer signed or locally verified based on commit-signature verification.

The release API reports prerelease=false despite the beta suffix in the tag. It also reports immutable=false. Record the raw metadata rather than collapsing these fields into a single release-channel claim.

## 11. Pinned media catalog findings

The pinned studio/backend/assets/media-models.json is schemaVersion 1, updated 2026-12-26. It identifies distinct image and video workflows and includes repository IDs, estimated download bytes, companion quantizations, default generation settings and some use restrictions. See model-compatibility-matrix.md.

This source corrects an important ambiguity in the initial model list: MiniMax-H3-Image is an image editing model in the pinned catalog, not a video generator. Video examples include Wan 2.2 TI2V 5B, NVIDIA Cosmos3 Edge/Nano and LTX-2.5. The LTX-2.5 catalog entry is explicitly labelled “Video with sound”. FLUX 3 Image Klein, Qwen-Image-2.1 and MiniMax-H3-Image have materially different catalog size and license notes.

Audio is handled through a dynamic audio.cpp catalog. The pinned source classifies task types as tts, music, asr and sep, and model status as supported, community, experimental, testing or wip. Kokoro and Qwen TTS are named in release notes. PocketTTS was not confirmed in the inspected pinned static catalog/release excerpt and remains UNVERIFIED.

## 12. API route correction and exact route registration

Pinned studio/backend/main.py lines 2414–2425 register:
- inference_router at /api/inference and /v1
- inference_studio_router at /api/inference
- video_router, video_openai_router and video_restyle_router at /api/inference
- media_catalog_updates_router and audio_tools_router at /api/inference
- video_openai_router also at /v1
- openai_fine_tuning_router and systemone_router at /v1

The backend source comment says Unsloth-only video endpoints are not exposed on the OpenAI-compatible prefix. The correct interpretation is that some video routes are Unsloth-specific while an OpenAI-compatible video router is also registered at /v1. Do not claim all video is outside /v1 or that all /api/inference routes are OpenAI-compatible.

The backend sets the OpenAPI path to /openapi.json. A runtime client must capture this schema from the exact pinned server, hash it, and derive request/response contracts. The exact audio operation paths and payloads remain to be read from pinned route source/OpenAPI; do not guess.

## 13. Project assessment summary

The four target repositories were read-only inspected at these main SHAs:
- Lux: f106aa4f564d843c91e5f28b442f45e6d5e0f554
- Filmtool: 7b12948d597bf1a62d76464a1c9e082026b5fe14
- 5-Senses Hearings: 2cd41bab38191a05e628c25520372898aec1cdb2
- Cryptnode: c9945a243278fb9e988d9e3cdf7932c68d195db5

Filmtool is the strongest media-job candidate because it already has an OTIO canonical timeline, pluggable renderer, FFmpeg media pipeline, structured StageResult, local ASR and explicit overwrite protection. Lux can accept AI reference assets only; its scientific measurements remain authoritative. 5-Senses Hearings is a candidate for optional task-specific speech/audio providers while preserving consent, local model registry and existing recognition. Cryptnode can evaluate Unsloth behind its existing restricted OpenAI-compatible inference gateway; model output remains untrusted and high-risk operations stay disabled.

No target project repository was modified. These are README-level initial assessments, not full source audits or implementation approvals. Details and boundaries are in project-integration-assessments.md.

## 14. New evidence and work-order artifacts

Added:
- release-verification.md
- model-compatibility-matrix.md
- hardware-compatibility-matrix.md
- licensing-matrix.md
- project-integration-assessments.md
- installation-validation.md
- security-validation.md
- media-adapter-contract.md

Installation, model downloads, runtime tests, API requests, generation tests, performance measurements and security tests remain NOT RUN. No install or model download was performed.

 
## 15. Capability route source audit

The pinned route modules were inspected, beyond router registration:
- inference.py defines chat/completions, completions, embeddings, responses, model/load/unload/status, audio generation/run/speech/transcription/translation/cancel/analyze, audio input/catalog/search/voice routes, and Studio image load/generate/queue/cancel/gallery routes.
- video.py defines Studio download-plan/load/generate/progress/queue/cancel/status/unload/gallery routes and a separate OpenAI-compatible video router for create/list/retrieve/content/delete.
- audio_tools.py defines additional audio format/options/gallery processing operations.
- audio_workflows.py identifies speak, clone, edit, convert, music, separate and transcribe.

This refines the earlier route table: image generation is in the Studio-specific router; video has both Studio-specific and OpenAI-compatible router families; audio operations exist in the inference router and additional Studio audio tools. Route decorators establish source presence, not runtime success. Every adapter operation still requires pinned OpenAPI schemas and contract tests.

Capability-specific work orders were added for image, video and audio/voice studies. These are source-audit/design tasks only and do not authorize installation or model downloads.

 
## 16. Official model-card license cross-check

A second-stage web review of official Hugging Face model cards refined the catalog screening:
- FLUX 3 Image Klein uses the FLUX Kommunity License v1.0: non-commercial model use with a limited commercial-output exception for qualifying users under US$5M gross annualized revenue including affiliates. It is not blanket permission for commercial fine-tuning or redistribution.
- Qwen-Image-2.1 uses the Qwen Research License Agreement: non-commercial research/evaluation only unless a separate commercial license is obtained.
- MiniMax-H3-Image license excludes the United States, EU, UK and Republic of Korea from its applicable territory; it describes a separate licensing path for excluded territories.
- LTX-2.5 uses the LTX-2.x Community License: commercial/production use at no cost under US$10M annual revenue; fine-tune transfer may require a paid license.
- Wan2.2-TI2V-5B-Diffusers identifies Apache-2.0.
- NVIDIA Cosmos3 Edge/Nano identify OpenMDW1.1 and state global commercial and non-commercial use.
- Kokoro-82M identifies Apache-2.0 weights; its inference stack can include separately licensed code/dependencies.
- Qwen3-TTS-12Hz-1.7B-VoiceDesign identifies Apache-2.0. Exact Unsloth integrated variant still needs verification.

Official model cards were read at mutable public main URLs; immutable model revisions and license file hashes are still required before use. PocketTTS remains unverified as an Unsloth-supported model. Updated matrices capture these distinctions.


## 17. Installer and security source review

Pinned install.sh and install.ps1 were inspected without execution. The Linux/macOS service setup defaults to 127.0.0.1:8888, with explicit environment overrides for LAN binding. The installer can attempt to install bubblewrap and tests namespace sandbox availability; when bwrap is absent or blocked, it reports that tool calls use software safeguards rather than an OS sandbox. Backend secure mode is enabled only by UNSLOTH_SECURE=1, and CORS behavior is mode-dependent; CORS is not authentication. These findings require separate runtime auth, bind-address and sandbox tests. See security-assessment.md.

No install, package installation, model download, driver change or host modification occurred.

 
## 18. Candidate model revision inventory

The following Hugging Face API revision SHAs were observed for some official model repositories:
- FLUX 3 Image Klein: 3b767ff9b5261d71645e2ec49d87d298d955238d
- LTX-2.5 family card: 69ecadd4932572caf956135d41cbcdbd697aa442 (not a substitute for LTX-2.5-Diffusers or Unsloth GGUF repo revisions)
- Cosmos3-Nano: 2cb71cf6eccc2a8146b1fe1de958835cdb6266d1
- Qwen3-TTS 1.7B VoiceDesign: 5ecdb67327fd37bb2e042aab12ff7391903235d3
- Kokoro README revision candidate: f17a83dcda694446c7ffa769019f23da0bf1288b

Qwen Image 2.1, MiniMax-H3-Image, LTX-2.5-Diffusers, LTX-2.5-GGUF, Wan 2.2 and Cosmos3-Edge exact repo revisions were not retrieved in this pass. These missing revision pins are blockers before model download. Even observed HF commit SHAs are not file SHA-256 hashes. See model-revision-inventory.md.

## 19. Deeper target source audit

The initial project assessments were expanded beyond README inspection:
- Lux contracts and source confirm explicit measured/calculated/heuristic/unknown provenance and disclose that its CMF is an analytic approximation, not official CIE tabulated data; CRI/TLCI/TM-30 are not implemented.
- Filmtool source confirms OTIO timeline, StageResult honesty states, pluggable FFmpeg renderer with tested GPU capabilities, resumable content-addressed render manager, explicit overwrite protection, ffprobe media ingestion and SHA-256 provenance. Existing optional LLM client is disabled by default, loopback-only by default, sends no media, does not expose tools, and treats output as advisory.
- 5-Senses Hearings source confirms explicit local-only model registration with pinned revisions, per-file SHA-256, quotas, symlink and pickle/PyTorch checkpoint rejection; faster-whisper requires a local model directory and refuses implicit downloads. The microphone bridge is loopback-only with bounded WAV inputs and explicit consent header/withdrawal behavior.
- Cryptnode source confirms a dependency-free gateway limited to /v1/models and non-streaming /v1/chat/completions; default loopback gateway/upstream, request/response limits, optional auth, explicit HTTPS remote opt-in, no tool execution, and model output untrusted. Authorization engine is fail-closed and explicitly not an OS sandbox.

This source review strengthens the project boundaries and integration recommendations in project-integration-assessments.md. No target repository code was changed and no target tests were executed.

 
## 20. Desktop, frontend, core and Docker architecture

Pinned source confirms the Desktop shell is a Tauri 2 / Rust app (studio/src-tauri), with React/Vite frontend (studio/frontend) and Python FastAPI backend (studio/backend). The native shell manages backend ownership, ports, loopback HTTP, auth, process lifecycle, diagnostics and updates. Core is a separate Python package/CLI; pyproject declares Apache-2.0 for the Python package, while Tauri bundle and backend source declare AGPL-3.0-only.

MCP is a FastMCP server and is explicitly off until the owner enables it because tools may use GPU or write files. Its modules cover models, text, images, audio, video, jobs, data, training, export, library, apps and cancellation. This is optional and should not be a required dependency for HTTP adapters.

No-PyTorch packaging has a notable source-level ambiguity: README advertises a no-PyTorch profile with GGUF, images, speech, documents and MLX; no-torch-runtime.txt describes itself as GGUF-only mode and is installed with --no-deps; pyproject also has separate huggingfacenotorch, Diffusers and audio/torchcodec extras. Treat each no-torch capability as unverified until a clean installation and workload-specific smoke test establish the dependency boundary.

The Studio Dockerfile describes Studio :8000, JupyterLab :8888 and optional SSH :22; it runs services as root in this image, prints generated credentials to logs unless configured, and its example port mappings are not explicitly loopback-bound. Docker deployment requires separate security approval and explicit 127.0.0.1 port mappings. See desktop-architecture.md.

 
## 21. Current release history, Windows signed-library release and open issues

GitHub releases API snapshot (2026-12-30) shows v0.1.944-beta as the newest application release, followed by v0.1.943-beta, v0.1.942-beta, v0.1.941-beta, v0.1.940-beta and v0.1.939-beta. Most carry a beta tag suffix while the GitHub prerelease flag is false; v0.1.941-beta is flagged prerelease=true. Keep these fields separate.

A distinct Windows-signed-files release (2026-12-30) is not an application installer. It contains 344 signed Windows library archives totaling about 9.56 GB, plus signed_files.json and SOURCES.md. Pinned source verifies archive hash, old/new file hashes and that PE replacements add certificate data only. The manifest itself is fetched over HTTPS and is not independently signed by this code; the release targets mutable main. The mechanism only activates when Windows Smart App Control is enabled. No assets were downloaded or verified locally.

Relevant open upstream issues on snapshot date: #28668 (queue slots), #28654 (embedding GGUF quant recognition), #28299 (KV cache invalidation on long chats), #28524 (SSD/offload concerns). Open PRs #28745, #28744, #28741 and #28738 address queue admission, embedding quant recognition, PyTorch update preservation and Windows pagefile-aware load planning, respectively. None was merged at snapshot. Do not assume fixes are in pinned v0.1.944-beta. See upstream-issues-and-prs.md.

 
## 22. Upstream test and CI inventory

The pinned repository includes dedicated CI for clean-machine install, no-PyTorch GGUF/API smoke, backend tests, frontend CI, native Tauri tests, live OS sandbox tests, Windows inference/installer smoke, Docker, CodeQL and dependency/security audits. The no-torch smoke explicitly uses install.sh --local --no-torch and downloads a public GGUF model; the Studio contract suite separately installs CPU PyTorch. This distinction must be preserved when evaluating the lightweight installer. Test path inventory includes GGUF cache/load, image, video job lifecycle, audio.cpp workflows/separation, MCP permissions, model lifecycle and account isolation. See test-suite-map.md.

No upstream CI job was executed by this work order. No test run IDs exist for our work. The test suite map is source inventory, not pass evidence.

 
## 23. Additional independent validation work orders

Added explicit GGUF inference validation and LoRA/QLoRA training validation work orders. The GGUF test requires explicit authorization for one exact model download and verifies no-PyTorch package inventory, API, load/generate/status/unload and telemetry. The training work order is a separate full PyTorch/accelerator profile with pinned dependencies, dataset/model rights, validate-only preflight, bounded run, evaluation and export/reload. Neither work order authorizes downloads or execution.


## 24. Continuation 002 — API, workload and integration acceptance foundation

The continuation adds the following evidence and work-order documents:

- [API contract inventory](api-contract-inventory.md) — source map and explicit unresolved OpenAPI capture requirements.
- [No-PyTorch workload matrix](no-pytorch-workload-matrix.md) — separates GGUF, image, video, audio, training, desktop and API claims.
- [Integration architecture specifications](integration-architecture-specifications.md) — Filmtool, Lux, 5-Senses Hearings, Cryptnode and StackAlign boundaries; target repositories remain untouched.
- [Security acceptance checklist](security-acceptance-checklist.md) — source review is distinguished from executed security tests.
- [Hardware installation readiness](hardware-install-readiness.md) — host inventory and explicit approval gates; installation remains blocked.
- [Reproducible acceptance test plan](../../work-orders/unsloth/creative-studio-acceptance-test-plan.md) — 15 tests with preconditions, requests/commands, expected outcomes, failure conditions and evidence requirements. All are NOT RUN.

The pinned source files independently fetched in this continuation include `README.md` (blob `5e7ca62f0e98eaf3357add64e3a19c18ee0cfd47`), `pyproject.toml` (blob `59647a2186d321a4b38c758cc9ef57ec9c61df9d`), `studio/backend/main.py` (blob `8632a74e2e1065dd491941feb87c68f14e64c9fc`), `studio/MCP.md` (blob `cf091ec84a8be20c182f9752b29fd98054d3f031`) and `studio/backend/assets/media-models.json` (blob `60aa6f7ae2e6fe6c0d0a1fac8d612c2f2ed3322a`). Guessed route paths `studio/backend/api/inference.py` and `studio/backend/api/video.py` returned 404 and are explicitly not used as evidence. Exact router module/route enumeration and runtime OpenAPI capture remain pending.

**No-PyTorch conclusion:** upstream documents a lightweight profile, but the workload matrix does not certify the entire Studio as PyTorch-free. GGUF, image, video, audio, training, desktop startup and API behavior each require separate runtime evidence.

**Continuation execution:** documentation only. No model weights, large release assets, dependencies, drivers, runtimes or system packages were downloaded or installed. No upstream runtime, Docker container, privileged script or sandbox experiment was executed. No target repository was modified.


## 25. Continuation 002 — route-level API, no-PyTorch discrepancy and runtime matrix

The deeper pinned-source pass resolved several previously open source-inventory items:

- The FastAPI app is assembled in `studio/backend/main.py`; the health path is `/api/health`, OpenAPI is `/openapi.json`, the inference router is mounted under both `/api/inference` and `/v1`, the Studio video router is under `/api/inference`, and the separate OpenAI video router is mounted under both prefixes. Audio gallery tooling is registered under `/api/inference`. The route inventory records source-confirmed examples and explicitly defers request/response schemas to a runtime OpenAPI capture.
- Relevant router modules are `studio/backend/routes/inference.py`, `video.py`, `audio_tools.py`, `models.py`, `mcp_servers.py` and `whisper.py`. The source tree contains `studio/backend/studio_mcp/tools/` modules for status, models, text, images, audio, video, jobs, data, training, export, library, apps and cancel.
- MCP source is more restrictive than an unqualified tool listing suggests: `studio/backend/studio_mcp/gate.py` requires a valid full-access API key and rejects workflow/inference-only keys; `tool_access.py` filters and refuses owner-disabled tools; `profile.py` limits tools by caller facts. The server remains off until owner enablement. These controls are source-confirmed, not runtime security-tested.
- The no-PyTorch story has a specific source discrepancy. The pinned README advertises GGUF, images, speech/documents and Apple Silicon MLX under the light profile, while `studio/backend/requirements/no-torch-runtime.txt` labels itself “GGUF-only”. The installer has an MLX stack step and pinned tests assert that the step runs in no-torch installs. This supports a platform/workload-specific investigation, not a blanket claim. The no-torch test files exist in source but were not executed by this audit.
- Desktop updater review now includes `studio/src-tauri/src/desktop_updater.rs`: source implements minisign verification of downloaded update bundles and SHA-256 comparison against the release record. No bundle was downloaded or locally verified.

New/updated documents:

- [API contract inventory](api-contract-inventory.md) — route prefixes, source module paths, OpenAI-compatible examples and MCP gate behavior.
- [No-PyTorch workload matrix](no-pytorch-workload-matrix.md) — reconciles README claims, GGUF-only dependency-file label, MLX installer step and test inventory.
- [Runtime compatibility report](runtime-compatibility-report.md) — CPU/CUDA/ROCm/Vulkan/MLX/audio.cpp and OS/architecture boundaries.
- [Security acceptance checklist](security-acceptance-checklist.md) — MCP key/permission controls and updater signature source evidence.
- [Reproducible acceptance test plan](../../work-orders/unsloth/creative-studio-acceptance-test-plan.md) — exact source-confirmed health/model/chat/video/audio paths where available; schema-derived payloads remain a precondition.

Important pinned source blobs: `studio/backend/requirements/no-torch-runtime.txt` = `8d55c5d3234142341674cc525f088dc52b9775db`; `studio/backend/routes/inference.py` = `dbb3af51a65873502a918d8e3ef3019590a11db1`; `studio/backend/routes/video.py` = `42b777177f19759735c539f67698ca2d46c9e723`; `studio/backend/routes/audio_tools.py` = `c7a3fd88ea813d9cf1f4092baad5fe57cf3b186d`; `studio/backend/mcp_server.py` = `b16e042c6913820c1766b8a9669756da66276f1b`; `studio/backend/studio_mcp/gate.py` = `448e9c57b2b1730bdb76c4018802f306dae07b8d`; `studio/backend/studio_mcp/tool_access.py` = `b92221a128300cc9da4302127cb55eed9ec89b95`; `studio/src-tauri/src/desktop_updater.rs` = `be49c96c9f47dfdfb8cf882b3fe6d6920db5b394`.

No runtime API, MCP, update, workload, benchmark or security test was executed. All test outcomes remain NOT RUN. No downloads or installations were performed.


## 26. Continuation 003 — acceptance harness and integration readiness

The existing PR head was reconciled against the documented baseline `f40908ba3088eb00c34322875d2cb3b2d5623043`; the branch matched exactly before this continuation. PR #8 remained open and draft. The PR base `main` remained at `acc99ac372cc3d8c3daec0418fad2c89806c3d29` at reconciliation. No branch history was rewritten.

### Pinned source re-check

The following upstream files were fetched from the exact pinned commit during this continuation:

- `README.md` (blob `5e7ca62f0e98eaf3357add64e3a19c18ee0cfd47`)
- `pyproject.toml` (blob `59647a2186d321a4b38c758cc9ef57ec9c61df9d`)
- `studio/backend/main.py` (blob `8632a74e2e1065dd491941feb87c68f14e64c9fc`)
- `studio/backend/requirements/no-torch-runtime.txt` (blob `8d55c5d3234142341674cc525f088dc52b9775db`)
- `studio/backend/assets/media-models.json` (blob `60aa6f7ae2e6fe6c0d0a1fac8d612c2f2ed3322a`)
- `studio/MCP.md` (blob `cf091ec84a8be20c182f9752b29fd98054d3f031`)

The no-PyTorch interpretation remains intentionally qualified: the README advertises a broad light profile; the dedicated dependency file says GGUF-only; MLX has a separate installer path; and the media catalog's GGUF companion sizes do not establish the dependency graph of a full image/video/audio pipeline. `pyproject.toml` has core and optional dependency declarations, including torch-related and Diffusers entries. No workload execution was performed.

### New continuation deliverables

- Acceptance harness specification with the required evidence envelope and verdict/failure taxonomy.
- Versioned provider adapter contract, OpenAPI/MCP schema capture procedure and capability negotiation matrix.
- Workload runtime/dependency matrix and no-PyTorch claim reconciliation.
- Security threat model, 22-case negative-test matrix and model supply-chain policy.
- Hardware qualification procedure and model qualification manifest specification.
- Shared adapter architecture and separate readiness specifications for Filmtool, Lux, 5-Senses Hearings and defensive-only Cryptnode.

### Validation and limitations

All additions are documentation. No runtime implementation, dependency installation, model download, PyTorch/CUDA/ROCm installation, driver/system change, privileged script, Docker, sandbox experiment or target-repository modification occurred. No OpenAPI capture, model inference/generation, hardware benchmark, security negative test, cancellation test or integration test ran. All such results remain NOT RUN. Hardware readiness is INSUFFICIENT EVIDENCE because no host profile was supplied. Runtime installation and model downloads remain BLOCKED — USER APPROVAL REQUIRED.

A directory fetch attempt for `.github/workflows` did not establish workflow absence (GitHub Contents API returned 404 for a directory request); therefore no claim is made that the repository has no workflows. Exact-head workflow-run and status queries are required after the final push. No local repository checkout/command runner is available in this execution, so Markdown lint, link checker, compilation and test commands were NOT RUN.
