# Upstream Test Suite and CI Map

Pinned source baseline: 286bf614d873407cbeff6c5cd54a4abe1c7eedd6. This maps upstream test infrastructure; no upstream tests were executed by this work order.

## Major CI workflows

| Workflow | Evidence / purpose | Integration relevance |
|---|---|---|
| clean-machine-install-ci.yml | Cross-platform clean machine install matrix; installer scripts, setup scripts and dependency stack | Install profile reproduction and platform compatibility |
| studio-inference-smoke.yml | Ubuntu workflow installs local source with install.sh --local --no-torch, then exercises GGUF inference/API, tools and vision | Best upstream pattern for lightweight install and GGUF/API smoke; it downloads a public GGUF model |
| studio-backend-ci.yml | Backend unit and contract tests across Studio backend and dependent core paths | API, inference, model lifecycle, audio/video and account isolation |
| studio-contract-tests-ci.yml | Studio contract tests; workflow installs CPU PyTorch and many backend dependencies | Not a no-PyTorch test; distinguishes backend contract coverage from lightweight profile |
| studio-frontend-ci.yml | Frontend typecheck/lint/tests and Playwright smoke/interaction suites | UI correctness, not provider API correctness |
| studio-tauri-native-ci.yml | Native Rust unit tests on Windows/macOS/Linux | Desktop lifecycle, process supervision, native shell |
| studio-tool-sandbox-live.yml | Live bwrap/Linux sandbox, macOS Seatbelt and Windows confinement checks; requires actual live confinement evidence | OS sandbox verification; do not infer from skipped tests |
| studio-windows-inference-smoke.yml | Windows inference smoke | Windows-specific backend and memory compatibility |
| studio-windows-installer-smoke.yml | Windows installer smoke | Native installation, Smart App Control and dependencies |
| docker-publish.yml / docker-publish-rocm.yml | Docker image build/publish | Container profile only; separate security review required |
| codeql.yml / security-audit.yml / lockfile-audit.yml | Static/security and dependency audits | Supply-chain and source-level checks |

## Relevant test families in pinned source

- GGUF discovery/cache/load: test_custom_gguf_discovery.py, test_cached_gguf_routes.py, test_inference_status_loaded_gguf.py, test_gguf_client_tools_beside_studio_tools.py.
- Image pipelines: test_diffusion_minimax_h3_image.py, test_diffusion_gguf_int8_qwen_image.py, test_generation_defaults_reference_workflows.py, test_diffusion_workflow_unload.py.
- Video jobs: test_account_openai_video_pin.py, test_account_video_cancel_handoff.py, test_account_video_generation_owner.py, test_account_video_generation_reservation.py, test_account_video_idle_cancel.py, test_account_video_progress_handoff.py.
- Audio runtime: test_audio_cpp_catalog.py, test_audio_cpp_models.py, test_audio_cpp_separation.py, test_audio_cpp_server_http.py, test_audio_run_cancel.py, test_audio_tts_cancellation.py, test_audio_workflows.py, test_audio_voices.py.
- MCP and permissions: test_mcp_access_route.py, test_mcp_access_setting.py, test_mcp_api_key_hides_saved_headers.py, test_mcp_apps.py, test_api_key_tool_confirm.py, test_api_key_sandbox_level.py.
- Model identity and lifecycle: test_inference_model_identity.py, test_inference_model_validation.py, test_loaded_inference_models.py, test_inference_worker_shutdown_exit.py.
- Account isolation: test_account_inference_isolation.py and multi-account MCP/image/video tests.

Test filenames are an inventory, not evidence of passing tests or exhaustive behavior. Inspect test contents and fixtures before relying on them.

## Important CI distinction

The upstream no-torch smoke workflow is explicitly a real install/inference smoke and downloads public GGUF weights. The Studio contract test workflow installs CPU PyTorch and is therefore not proof that no-PyTorch installation works. Keep these test profiles separate.

The live sandbox workflow requires a live confinement pass on each OS leg; a suite that only skipped proves nothing. The workflow includes Ubuntu x86_64/ARM64, macOS and Windows legs. This is stronger than a static check but must still be rerun on the host and release being evaluated.

## Suggested validation sequence for this integration

1. Reproduce pinned no-PyTorch install on approved Linux host; verify package inventory.
2. Run the exact upstream lightweight GGUF smoke with a small, licensed/public model only after explicit model-download approval.
3. Run route contract tests from captured OpenAPI.
4. Run image, video and audio test families independently with exact model pins and licenses.
5. Run sandbox and negative security tests in a disposable host/container.
6. Run Windows/macOS/ARM64 only on corresponding native hosts.
7. Record workflow run IDs, exact commit, hardware, downloaded bytes, output hashes and NOT RUN for unavailable targets.

## Acceptance

The CI/test map is SOURCE-VERIFIED from pinned workflow and test path inventory. No upstream tests, CI jobs or model generation were executed in this work order.
