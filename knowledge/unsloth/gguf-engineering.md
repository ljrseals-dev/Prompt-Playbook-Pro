# GGUF Engineering

## Technical explanation
GGUF is a model/container format commonly served by llama.cpp; it is not a universal image, video or audio runtime. Upstream documents GGUF chat and a GGUF chat-template scanner. Inspect model metadata and chat templates before execution.

## Sources
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/MCP.md
- https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-gguf

## Example
For an approved test: resolve exact model repository/revision, enumerate files, verify SHA-256 against a trusted manifest, inspect metadata/template, plan load, load, prompt, unload. No model downloaded here.

## Failure conditions
Hash mismatch, malformed metadata, unsupported quantization, template scanner refusal, load OOM, stale model id.

## Security
A scanner is not a sandbox. Template and metadata are untrusted; no arbitrary tool execution.

## Acceptance
Actual load/generate/unload transcript plus artifact hashes and resource telemetry.