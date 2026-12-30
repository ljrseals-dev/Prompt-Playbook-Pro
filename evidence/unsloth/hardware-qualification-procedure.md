# Hardware Qualification Procedure

**State:** WRITTEN — NOT COMPILED/RUN. Host specifications are INSUFFICIENT EVIDENCE.

## 1. Qualification identity

Capture OS edition/version/build/kernel, architecture/ABI, CPU exact model/core topology/instruction flags, installed/available RAM, GPU vendor/model/count, dedicated/shared VRAM, driver, CUDA/ROCm/Vulkan/Metal/MLX versions already present, Python/runtime versions, disk/filesystem/free capacity, storage throughput and network/offline policy. Do not install or update any component during qualification.

## 2. Workload identity

Record model architecture, repository and immutable revision, file hashes, quantization, context length, tokenizer, companion artifacts, input dimensions, media duration/frame count/sample rate, output format and concurrency. A model's download size is not a RAM, VRAM or performance estimate.

## 3. Evidence classification

| Class | Meaning | Permitted claim |
|---|---|---|
| SOURCE-CONFIRMED | Exact pinned code/config path exists | Source contains the code path |
| UPSTREAM-DOCUMENTED | Official documentation states compatibility | Upstream documents support |
| COMMUNITY-REPORTED | Third-party report | Anecdotal, not qualification |
| LOCALLY VERIFIED | Exact host/workload completed with evidence envelope | Only that exact combination passed |
| UNSUPPORTED | Explicit upstream incompatibility or failed qualified test | Do not offer that combination |
| UNKNOWN | No adequate evidence | INSUFFICIENT EVIDENCE |

## 4. Procedure

1. Obtain explicit host inventory authorization; collect read-only system metadata.
2. Pin application source and binary digest; verify signature/integrity under policy.
3. Select one workload and exact model revision; independently review license and supply chain.
4. Inspect the dependency graph and native runtime requirements without installing anything.
5. Establish disk, RAM, VRAM, CPU, concurrency and thermal budgets using documented measurements; do not infer from weight-file size.
6. Confirm accelerator and driver compatibility from exact upstream source/docs for that revision.
7. Obtain separate approval for any installation, download or execution. This document itself authorizes none.
8. Run bounded synthetic acceptance with resource sampling and artifact validation.
9. Repeat offline after approved staging to detect hidden network dependency.
10. Record PASS only for that exact OS/architecture/hardware/runtime/model/workload tuple.

## 5. Resource and performance evidence

Record sampling interval, tool/source, peak and baseline values, memory type, disk read/write, throughput, wall time, queue wait, load/unload time, temperature/power where available, output quality criteria and measurement error. Do not extrapolate to other model revisions, quantizations, devices or resolutions.

## 6. Current disposition

No user machine profile is available in this work order. No model was downloaded, no benchmark was run and no runtime was installed. Hardware readiness remains INSUFFICIENT EVIDENCE; installation remains BLOCKED — USER APPROVAL REQUIRED.
