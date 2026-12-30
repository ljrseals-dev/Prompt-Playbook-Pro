# Security Model

## Technical explanation
Unsloth release notes describe a GGUF chat-template scanner; README documents sandboxing and remote access controls. These controls must be evaluated independently and are not equivalent to a complete OS sandbox.

## Sources
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/studio/backend/main.py

## Example
Threat model each boundary: model file, template, prompt, upload, plugin/tool, filesystem, process, network listener, API key and generated artifact.

## Failure conditions
Unauthorized bind address, missing authentication, path traversal, oversize body, unbounded job, unsafe tool invocation.

## Security
Fail closed; deny side effects on invalid input; localhost default; explicit LAN approval; no public exposure; consent-gated voice cloning.

## Acceptance
Adversarial test matrix and evidence logs; no green status without a verification record.