# Model and Runtime Supply-Chain Policy

**Applies to:** Unsloth Creative Studio providers and future adapters.  
**Status:** POLICY SPECIFICATION; no model artifacts downloaded or verified.

## Admission requirements

No model, tokenizer, companion file, executable, runtime wheel, native library or desktop update is admitted solely because it is hosted by the upstream project or a popular model hub.

Before admission record:
- Exact repository and immutable commit/revision; no floating `main`, `latest` or mutable tags as final identity.
- Full file inventory, byte sizes and SHA-256 for every required artifact.
- Source URL and acquisition timestamp; redirects and mirror origin.
- Publisher identity and signature verification result where a supported signature exists.
- License text and its own revision/hash, use restrictions, territories, attribution and redistribution obligations.
- Model architecture, task, tokenizer/config, quantization and companion-file relationships.
- Runtime, native dependencies, supported OS/architecture and accelerator.
- Security review for pickle or executable serialization, custom code, install hooks and native binaries.
- Intended use, privacy/data retention and consent requirements.

## File-format handling

Prefer non-executable weight formats such as safetensors or GGUF where supported and compatible. Do not deserialize pickle-based or executable model formats in the acceptance process. Treat `.pt`, `.pth`, `.bin`, custom code, archives, scripts and model metadata as untrusted until statically inspected and approved. Archive extraction must prevent path traversal, symlink escape, decompression bombs and overwrite of existing files.

## Hash and signature semantics

SHA-256 confirms byte identity relative to a known digest; it does not prove publisher identity, safety, licensing or quality. Signatures require a trusted key, valid signature, correct artifact binding, freshness and anti-rollback policy. Preserve verification output and key provenance. Missing signature or digest is a blocker under the strict admission policy unless a separately approved exception is documented.

## Download and network policy

This work order authorizes no model or binary downloads. Future download operations require exact artifact allowlist, destination, byte/disk budget, domains, proxy policy, retention and rollback approval. No automatic download on model selection, adapter connection or API request. No remote fallback when offline.

## Updates

Updater acceptance requires signature verification and SHA-256 validation before installation, plus anti-replay/anti-downgrade checks and atomic rollback. Pinned desktop updater source contains minisign and SHA-256 verification code, but no bundle was downloaded or locally verified here. Do not mark updater verified.

## Provenance lifecycle

Bind each output to source input hashes, model revision/file hashes, runtime and accelerator versions, API schema digest, generation parameters, job ID, timestamps and artifact validator result. Retain parent-child provenance across editing/transcoding. Do not expose private source media or secrets in logs.

## License and voice rights

The Studio license does not grant rights to model weights or generated voices. Review each model and companion repository independently. Voice cloning or identity simulation requires documented authorization from the source-voice rights holder and any required speaker consent; no consent means deny.

## Exceptions

Exceptions must identify artifact, risk, reason, scope, expiry, approver and compensating controls. No exception may waive hash verification, user authorization, secret protection or the prohibition on untrusted executable model code.
