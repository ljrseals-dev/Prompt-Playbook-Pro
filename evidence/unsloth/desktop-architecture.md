# Unsloth Desktop, Studio, Core and Docker Architecture

Pinned source: 286bf614d873407cbeff6c5cd54a4abe1c7eedd6  
Status: SOURCE-VERIFIED architecture inventory; no build or runtime execution.

## Product layers

### Desktop shell

- Tauri 2 / Rust application in studio/src-tauri.
- Cargo package name: unsloth-studio; product identifier ai.unsloth.studio.
- Rust source includes backend process ownership, port selection, loopback HTTP, native auth, install/preflight, update handling, process lifecycle, diagnostics, OS-specific WebView integration and permission controls.
- Tauri config builds the React frontend from studio/frontend and includes a Content Security Policy for local IPC/loopback plus selected Hugging Face domains.
- Updater points to GitHub Releases latest.json and configures a minisign public key. Rust dependencies include minisign-verify and SHA-256 support. This is source evidence of a signature-verification mechanism, not proof each release artifact was locally verified in this audit.
- Tauri bundle metadata declares AGPL-3.0-only.

### Studio frontend

- React/Vite app in studio/frontend.
- Node requirement in package.json: Node 20.19+ or 22.12+.
- Build runs typecheck then Vite build; tests, lint, bundle checks and catalog checks are defined.
- Tauri frontendDist points to frontend/dist.

### Studio backend

- Python FastAPI backend in studio/backend.
- OpenAPI path: /openapi.json.
- Provides chat/inference, model lifecycle, media generation, job management, artifacts, galleries, training and MCP.
- Backend source header declares AGPL-3.0-only.
- API routes are split between OpenAI-compatible router families and Studio-specific routes. See api-integration.md.

### Core package

- Python package name: unsloth, requires Python >=3.9,<3.15 in pinned pyproject.toml.
- Project metadata declares Apache-2.0.
- CLI entrypoint: unsloth = unsloth_cli:app.
- Optional dependency groups include studio, huggingfacenotorch, huggingface, gguf, triton, torchao and version-specific audio/torchcodec bundles.
- The package and Studio backend have different dependency/licensing surfaces; do not assume the Python core license applies to Desktop or backend.

### MCP

- FastMCP server in studio/backend/mcp_server.py.
- Source docstring says server is off until owner enables it because some tools use GPU or write files.
- Tool modules include status, models, text, images, audio, video, jobs, data, training, export, library, apps and cancel.
- MCP instructions describe load-before-generate and model eviction behavior, job tracking and cancellation.
- Local filesystem paths are meaningful only when the caller runs on the Unsloth Studio computer; remote clients must send data or Studio IDs.
- MCP is an optional agent interface, not required for HTTP provider integration.

## Installation profile distinctions

- README documents a no-PyTorch light profile and advertises GGUF, images, speech/documents and Apple Silicon MLX; training needs the full install.
- The pinned studio/backend/requirements/no-torch-runtime.txt header explicitly calls its runtime “GGUF-only” and says it is installed with --no-deps to prevent transitive torch resolution.
- The installer contains a separate Apple Silicon MLX stack step; a pinned source test asserts that this step runs for no-torch installs. This is source/test inventory, not evidence that an MLX model was generated successfully.
- The no-torch requirements contain MLX-related dependencies and refer to a separately pinned Diffusers dependency; Studio requirements distinguish GGUF from torch-bound Diffusers. Do not flatten this into one universal runtime profile.
- Audio.cpp is an optional native runtime. Its presence does not prove the complete Studio audio workflow works in a no-torch install.
- Training is a distinct full PyTorch profile.
- Preserve the README/dependency-file scope discrepancy and require per-OS/per-workload runtime evidence before claiming image, video, audio or documents are torch-free.

## Docker

Pinned docker/Dockerfile.studio describes a full image layering Studio, JupyterLab and optional SSH over the core training image:
- Studio service: port 8000.
- JupyterLab: port 8888.
- SSH: port 22; disabled unless a public key/SSH key is supplied.
- Studio/Jupyter passwords are supplied by environment or generated and printed to logs.
- Dockerfile comments state services run as root in this image; non-root parity is a follow-up.
- Example docker run maps ports with -p 8000:8000 and -p 8888:8888. Such mappings can expose on all host interfaces; use explicit loopback host mappings (127.0.0.1:8000:8000 and 127.0.0.1:8888:8888) for local-only access and do not publish SSH unless specifically approved.
- CPU mode may allow Studio chat, Data Recipes, GGUF and Jupyter, but not training.

Docker is not the recommended first validation path unless a container environment is explicitly selected. Do not run the example command without revising its port bindings and reviewing credentials.

## Acceptance

Architecture and source configuration are SOURCE-VERIFIED. Desktop build, frontend tests, Docker build, container runtime, updater signature verification, and per-profile PyTorch absence are NOT RUN.


## Windows signed-library support

Pinned core includes unsloth/_windows_signed_files.py. On Windows with Smart App Control enabled, it can fetch signed replacement libraries. It verifies archive SHA-256 against a manifest, old/new file SHA-256, and that PE changes are limited to certificate-table/checksum plus appended certificate bytes. The auxiliary Windows-signed-files release is not an application installer; it is a mutable-main-targeted set of signed library archives. The manifest is HTTPS-delivered but not independently signed by this code. See upstream-issues-and-prs.md.
