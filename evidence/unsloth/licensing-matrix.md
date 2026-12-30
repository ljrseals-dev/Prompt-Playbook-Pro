# Unsloth Licensing Matrix

Status: upstream catalog plus official model-card/license screening. This is not legal advice or final legal approval.

| Component / model | Official license evidence | Preliminary handling |
|---|---|---|
| Unsloth Python package | Pinned pyproject.toml declares Apache-2.0 | Applies to package under its license files; not automatically Desktop, Studio, bundled code or models |
| Studio backend | Pinned backend source header identifies AGPL-3.0-only and points to studio/LICENSE.AGPL-3.0 | Treat backend as separately licensed; review complete license and distribution/network obligations |
| Desktop shell | Pinned studio/src-tauri/tauri.conf.json declares AGPL-3.0-only for the Tauri bundle; Cargo package is unsloth-studio | Desktop native shell has its own AGPL-3.0-only distribution obligations; review source and bundled components independently |
| FLUX 3 Image Klein | FLUX Kommunity License v1.0. Non-commercial model use; commercial output generation is permitted for a Qualifying User with gross annualized revenue below US$5M including affiliates, subject to license conditions. Qwen3-VL text encoder is Apache-2.0. | Not blanket commercial permission for model training, fine-tuning, distribution or all production activity. Read full license and obtain separate BFL license for other uses. |
| Qwen-Image-2.1 | Qwen Research License Agreement, release date 2026-09-20. Defines non-commercial as research/evaluation only and prohibits commercial purpose without separate license. | Block commercial use until separate commercial license is obtained. |
| MiniMax-H3-Image | MiniMax-H3-Image Community License Agreement dated 2026-11-10. Applicable territory excludes US, EU, UK and Republic of Korea; license text says contact MiniMax for a separate license in excluded territories. | Geographically blocked in excluded territories unless a separate license is obtained. Do not treat this as a simple blanket global license. |
| LTX-2.5 | LTX-2.x Community License Agreement. Commercial/production use at no cost under US$10M annual revenue; above that requires paid commercial agreement. Transfer of fine-tunes may require paid license. | Revenue is measured across entity and affiliates; verify exact terms for distribution, fine-tune transfer and production use. |
| Wan 2.2 TI2V 5B | Official model card identifies Apache-2.0. | Model license is permissive subject to Apache terms and applicable safety/use obligations. |
| NVIDIA Cosmos3 Edge/Nano | Official model cards identify OpenMDW1.1; model card states ready for commercial and non-commercial use, global deployment geography. | Review full OpenMDW1.1 text, restrictions and obligations before production. |
| Kokoro-82M | Official model card identifies Apache-2.0 weights; its README notes MIT inference code in a separate Space and GPLv3 espeak-ng dependency in that implementation. | Separate weights, inference implementation, voices and pronunciation dependencies; don't assume one license covers all. |
| Qwen3-TTS | Official Qwen model card for Qwen3-TTS-12Hz-1.7B-VoiceDesign identifies Apache-2.0. | Pin the exact Qwen3-TTS variant and check any companion voice/model assets separately. Unsloth's exact integrated variant remains to be verified. |
| PocketTTS | No pinned Unsloth model catalog/release evidence established in this audit. | UNVERIFIED; no model use until exact source and license are established. |
| audio.cpp | Upstream says optional prebuilt runtime; independent repository/license. | Track as third-party component; inspect exact pinned source/license. |
| GGUF companion quantizations | Separate companion repositories listed in Unsloth media catalog. | Verify companion repository and original model license independently. |

## Rules

- Application, backend, model weights, tokenizer, VAE/encoder, adapters, quantized companions, audio engines, datasets and source voices each need provenance/license records.
- Quantization does not remove or replace the original model license.
- A model card summary is not a substitute for full license text.
- Block unknown, region-restricted or non-commercial artifacts from incompatible uses.
- Generated outputs require a separate rights/terms assessment; model license alone does not guarantee output ownership or clearance.
- Voice cloning requires source-voice authorization independently of the model license.

## Official model sources

- FLUX: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Qwen Image: https://huggingface.co/unsloth/Qwen-Image-2.1
- MiniMax image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Wan 2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Cosmos3 Edge: https://huggingface.co/nvidia/Cosmos3-Edge
- Cosmos3 Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Qwen3-TTS: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign

Acceptance: this screening matrix has official model-card support for the listed terms; full license texts, immutable model revisions, dependency/license graph and legal review remain outstanding.
