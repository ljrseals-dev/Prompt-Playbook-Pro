# Model Revision Inventory — Unsloth Candidate Workloads

**Purpose:** separate immutable model revisions from the Unsloth source revision.  
**Upstream Unsloth source:** 286bf614d873407cbeff6c5cd54a4abe1c7eedd6.  
**Status:** partial metadata discovery; no model weights downloaded.

| Candidate | Model repository / card | Observed revision | State / caveat |
|---|---|---|---|
| FLUX 3 Image Klein | https://huggingface.co/black-forest-labs/flux-3-image-klein | 3b767ff9b5261d71645e2ec49d87d298d955238d | HF model API returned this SHA; model card is gated/auto access. Pin this revision before download. |
| Qwen Image 2.1 | https://huggingface.co/unsloth/Qwen-Image-2.1 | NOT ESTABLISHED | Official card/license inspected, but model API revision was not retrievable in this pass. |
| MiniMax-H3-Image | https://huggingface.co/MiniMaxAI/MiniMax-H3-Image | NOT ESTABLISHED | Official card/license inspected; model API revision not retrieved. |
| LTX-2.5 family | https://huggingface.co/Lightricks/LTX-2.5 | 69ecadd4932572caf956135d41cbcdbd697aa442 | HF API revision for base LTX-2.5 family card. Not a substitute for the distinct LTX-2.5-Diffusers or Unsloth GGUF repo revisions. |
| LTX-2.5 Diffusers | https://huggingface.co/Lightricks/LTX-2.5-Diffusers | NOT ESTABLISHED | Exact repository revision not retrieved. |
| LTX-2.5 GGUF | https://huggingface.co/unsloth/LTX-2.5-GGUF | NOT ESTABLISHED | Exact repository revision not retrieved. Quantized derivatives carry LTX-2.x Community License. |
| Wan 2.2 TI2V 5B Diffusers | https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers | NOT ESTABLISHED | Official card identifies Apache-2.0; exact repo revision not retrieved. |
| Cosmos3 Edge | https://huggingface.co/nvidia/Cosmos3-Edge | NOT ESTABLISHED | Official card identifies OpenMDW1.1; exact repo revision not retrieved. |
| Cosmos3 Nano | https://huggingface.co/nvidia/Cosmos3-Nano | 2cb71cf6eccc2a8146b1fe1de958835cdb6266d1 | HF model API revision; model card identifies OpenMDW1.1. |
| Kokoro-82M | https://huggingface.co/hexgrad/Kokoro-82M | f17a83dcda694446c7ffa769019f23da0bf1288b | Revision observed on an official model-card README commit; verify repo revision and full artifact tree before use. |
| Qwen3-TTS 1.7B VoiceDesign | https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign | 5ecdb67327fd37bb2e042aab12ff7391903235d3 | HF model API revision; Apache-2.0 card. Does not prove this exact variant is what Unsloth Studio currently selects. |
| PocketTTS | No pinned upstream model repository established | NOT ESTABLISHED | Unsloth support remains UNVERIFIED. |

## Revision rules

- A source repository SHA and a model repository SHA are different trust objects.
- Pin the model repo SHA, then pin every file or snapshot manifest at that revision.
- Record license text and card revision at the same immutable revision.
- Recompute SHA-256 for downloaded model artifacts. HF repo commit SHA is not a substitute for file SHA-256.
- GGUF companion repo and original full-precision model repo may have separate revisions and separate provenance.
- Never treat the base LTX-2.5 model card revision as the LTX-2.5-Diffusers or Unsloth GGUF revision.

## Acceptance

The listed observed revisions are candidate pins only. Missing revisions must be resolved before model download. No model artifact hashes, downloads or inference results exist yet.


## Provenance gate clarification

The media catalog's `downloadBytes`, quantized companion sizes and workflow identifiers are discovery metadata, not immutable model pins. For each selected artifact, record the model repository commit SHA, per-file SHA-256, license text at the same revision, companion repository/revision, and runtime compatibility evidence. No model weights were downloaded in this audit. Missing revisions remain blockers, not permission to use a floating branch.
