# Work Order — Unsloth Upstream Audit

**ID:** `PPP-UNSLOTH-UPSTREAM-AUDIT-001`  
**Parent:** `PPP-UNSLOTH-CREATIVE-STUDIO-LEARNING-INTEGRATION-001`  
**Owner:** Apple Cider orchestrator  
**Branch:** `ppp/unsloth-upstream-research`  
**Status:** ACTIVE — source inventory partially complete

## Objective

Create a pinned, independently reviewable map of Unsloth Desktop, Studio, Core, runtimes, APIs, model catalog, install paths, security boundaries and release artifacts.

## Scope

- Inspect the exact release `v0.1.944-beta` at `286bf614d873407cbeff6c5cd54a4abe1c7eedd6`.
- Compare release-tag source with mutable upstream main; never silently substitute main for the pinned tag.
- Inspect README, pyproject, install scripts, desktop build manifests, backend routes, model catalogs, GGUF loader/scanner, media pipeline, MCP, Docker and tests.
- Inventory release assets, hashes, signature status and platform formats.
- Inventory open critical/high issues and PRs that materially affect install, security, inference or media.

## Prohibited

- No software installation.
- No model downloads.
- No remote exposure or credentials.
- No modifications to upstream.
- No assumptions that chat API implies media API.
- No claim of successful runtime or model behavior without actual execution.

## Required outputs

1. Upstream file/module inventory with pinned paths and commit references.
2. Release asset table: filename, platform, size, SHA-256 source, signature verification state.
3. Dependency/install profiles including the no-PyTorch path.
4. Capability matrix for each model/task/runtime.
5. Endpoint matrix generated from actual OpenAPI and route source.
6. Security boundary and default exposure analysis.
7. Open issue/PR risk register.
8. Exact unknowns and blockers.

## Acceptance

- All claims tied to source path, tag/revision, and evidence type.
- Mutable main references clearly labeled.
- Every unverified claim marked DOC-CLAIM or UNVERIFIED.
- No install, model inference, performance or security test marked complete unless executed.
- Independent reviewer can reproduce source lookups and compare the pin.

## Current checkpoint

Release tag and full SHA confirmed. GitHub release page reports verified commit signature. Installer artifact hashes and signatures remain unverified. Main branch source inspection has identified distinct OpenAI-compatible and Unsloth-specific route families; release-pinned route audit remains pending.
