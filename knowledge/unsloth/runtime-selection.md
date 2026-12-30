# Runtime Selection

## Technical explanation
Do not collapse all workloads into one backend. Upstream README documents `UNSLOTH_LLAMA_CPP_BACKEND` values `vulkan`, `cpu`, `cuda`, `rocm`, `auto` specifically for llama.cpp GGUF chat. Media and training pipelines require independent discovery.

## Sources
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/pyproject.toml

## Example
Resolve `(task, model revision, format, OS, architecture, accelerator, runtime version)` to a supported configuration. Unknown combinations must return unsupported/unverified.

## Failure conditions
Backend wheel absent, driver/runtime mismatch, model format unsupported, device memory insufficient.

## Security
Do not automatically download or execute a runtime selected from untrusted model metadata.

## Acceptance
Each advertised mapping has source evidence and a real smoke test on the named host.