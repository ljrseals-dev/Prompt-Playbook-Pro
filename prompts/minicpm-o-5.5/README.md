# MiniCPM-o 5.5 integration collection

Dedicated 20-prompt engineering and acceptance collection for work order `5SH-MINICPM-O55-INTEGRATION-001`.

- [Prompt collection](prompts.md)
- [Machine-readable metadata](work-order.json)
- [Parent 5-Senses Hearings playbook](../5-senses-hearings/README.md)

This collection is a documentation/work-order resource. It does not add a runtime dependency to Hearings. It distinguishes model-specific claims from general engineering requirements and requires immutable revisions, per-file SHA-256, license review, network-denied inference and real acceptance evidence.

Do not interpret upstream hardware or benchmark claims as locally verified compatibility or performance.

## Execution 003 implementation findings

The companion Hearings repository inspected the pinned llama.cpp-omni source
revision and wrote a local C++ API wrapper for its O5 audio pipeline. The pinned
source contains the O5 enum/pipeline, but its README still describes MiniCPM-o
4.5 and its CMake files do not define the advertised server target. The Hearings
wrapper therefore uses the pinned omni library directly and reads generated
text from the runtime text queue.

Current evidence remains deliberately non-green:
- Model revision: 409762fc4236f3ed9b1e32bbcd68522a6ca4817f.
- Runtime revision: 151327f1755f0f63c5dd5e3b7ad1245d160ae09f.
- Ten declared model artifacts: 24,663,487,616 bytes (22.97 GiB).
- Local artifacts are absent and license review remains REVIEW_REQUIRED.
- Runtime wrapper and build workflow are written; compilation and real inference are pending.
- Initial implementation is one-shot audio-only; streaming/full-duplex is not claimed.
- Strict offline acceptance requires verified Linux network-namespace isolation.

See the Hearings [execution record](https://github.com/ljrseals-dev/5-Senses-hearings/blob/main/docs/MINICPM-O-5.5-INTEGRATION.md). This collection remains documentation-only and creates no runtime dependency.
