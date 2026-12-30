# Lux Integration Readiness

**Target:** `ljrseals-dev/Lux`  
**State:** DESIGN ONLY; target repository untouched.

## Candidate uses

Image-generation assistance, reference-image workflows, lighting and visual development, material/texture ideation and image-analysis assistance.

## Critical scientific boundary

Synthetic imagery is concept/reference material only. It must not be presented as measured illuminance, spectral power distribution, CRI/TM-30, calibrated color, chromaticity, physically measured lighting or validated material data. Keep generated references separate from measured/calibrated assets with explicit synthetic provenance.

## Adapter boundary and formats

A Lux-owned adapter invokes only negotiated image operations. Capture actual request/response schemas before constructing payloads. Validate input/output MIME, pixel dimensions, color profile, alpha behavior and output hashes. Do not assume image editing, inpainting, reference conditioning or batch support from a marketing label.

## Authentication and permissions

Per-Lux least-privilege key; no MCP or broad filesystem access. Explicit user approval for each generation/edit operation and source image. Respect source image rights and model license restrictions. No automatic model download.

## Offline and failure behavior

Local loopback only; no remote fallback. Unsupported model, unknown license, schema drift or resource preflight failure blocks the operation. Failed or cancelled outputs are not promoted into approved asset libraries.

## Acceptance criteria

Captured schema; approved model/revision/license; synthetic fixture and user-authorized reference tests; pixel/color metadata inspection; output hash/provenance; offline test; negative authorization tests; proof that generated references cannot overwrite scientific/calibrated measurements.

**Unresolved:** exact image API schema, model rights, reference-image semantics, color-management behavior, runtime/VRAM and Lux-side asset segregation. NOT RUN.
