# Unsloth Licensing Matrix

Status: initial source/catalog review; legal review NOT COMPLETED.

| Component / model | Evidence observed | Preliminary handling |
|---|---|---|
| Unsloth Python package | Pinned pyproject.toml declares Apache-2.0 | Applies to package under its license files; not automatically Desktop, Studio, bundled code or models |
| Studio backend | Pinned backend header identifies AGPL-3.0-only and points to studio/LICENSE.AGPL-3.0 | Treat backend as separately licensed; review complete license and distribution/network obligations |
| FLUX 3 Image Klein | Catalog note: commercial use only under $5M yearly revenue | Conditional commercial limitation; verify model-card license and revenue definition |
| Qwen-Image-2.1 | Catalog note: not for commercial use | Block commercial deployment pending exact model-card review |
| MiniMax-H3-Image | Catalog note: not licensed in US, EU, UK or South Korea | Geographic exclusion blocks use in those regions unless authoritative current terms differ |
| LTX-2.5 | Catalog note: commercial use only under $10M yearly revenue | Conditional commercial limitation; verify exact model card |
| Wan 2.2 TI2V 5B | No license note in catalog | UNKNOWN; no use until official model license verified |
| Cosmos3 Edge/Nano | No license note in catalog | UNKNOWN; no use until official model license verified |
| Kokoro / Qwen TTS / Qwen3-TTS | Named in release notes; model-specific license not established in this pass | UNKNOWN; inspect exact model and voice assets |
| audio.cpp | Upstream says optional prebuilt runtime; independent repository/license | Track as third-party component |
| GGUF companion quantizations | Separate companion repositories listed | Verify companion license and original model license independently |

Application, backend, model weights, tokenizer, VAE/encoder, adapters, quantized companions, audio engines, datasets and source voices each need provenance/license records. Quantization does not remove the original license. A model card summary is not a substitute for full license text. Unknown or restricted artifacts remain blocked. Generated outputs need a separate rights assessment.

This is a screening matrix, not legal advice or final license approval. Exact license texts, revisions and legal review remain outstanding.
