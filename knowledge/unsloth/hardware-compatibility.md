# Hardware Compatibility

## Technical explanation
Upstream README advertises several OS/GPU families and backend options, but support is workload-specific. The documented llama.cpp backend selector is not a universal media backend selector. CPU capability does not imply practical video throughput.

## Sources
- https://github.com/unslothai/unsloth
- https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements

## Example
Inventory OS/version, architecture, CPU, RAM, GPU, VRAM, driver, runtime libraries and storage. Test each model/task/backend combination independently.

## Failure conditions
No compatible wheel, driver mismatch, insufficient VRAM/RAM/pagefile, unsupported architecture or backend.

## Security
Avoid driver changes and privileged installs without approval. Monitor memory, disk and network.

## Acceptance
Per-host matrix backed by real smoke tests and measured resource data.