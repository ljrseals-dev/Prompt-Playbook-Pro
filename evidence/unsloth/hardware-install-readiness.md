# Hardware-Specific Installation Readiness

**State:** BLOCKED — USER APPROVAL REQUIRED. No installation is authorized by this document.

## Required host profile

Before any installation decision, record:

- OS edition/version/build, kernel, architecture and native package manager.
- CPU model, physical/logical cores and instruction-set support.
- Installed RAM and available RAM under normal load.
- GPU vendor/model/count, dedicated VRAM, driver and supported compute API/version.
- CUDA/ROCm/Vulkan/Metal versions if already present; do not install or change them during this assessment.
- Python version(s), existing environments and package manager.
- Available disk by filesystem/mount, free space, quota and filesystem type.
- Network policy, proxy, offline requirements and permitted download domains.
- User privilege level, endpoint protection and backup/recovery plan.
- Intended workloads and maximum concurrent jobs.

## Storage planning

Use upstream catalog byte counts only as download estimates. Plan separately for original model, quantized companion, temporary download, extracted files, cache, runtime, generated outputs and rollback. Peak disk requirement is not the model's advertised download size. Do not infer VRAM from file size; profile peak allocated/reserved memory only after explicit test approval.

## Readiness gates

| Gate | Required outcome | State |
|---|---|---|
| Host profile complete | All fields above recorded | BLOCKED |
| Model/revision pinned | Immutable repository revision and per-file manifest | INCOMPLETE |
| License review | License text pinned to same revision; territory/use/redistribution rights approved | INCOMPLETE |
| Artifact verification | Trusted origin, SHA-256 and signature policy defined | NOT RUN |
| Runtime compatibility | Exact OS/GPU/runtime/model combination supported by evidence | NOT RUN |
| Disk/RAM/VRAM budget | Headroom and concurrency limits documented | NOT RUN |
| Security scope | Local user, bind, auth, sandbox and filesystem boundaries approved | BLOCKED |
| Rollback | Restore plan and uninstall/cleanup verified | NOT RUN |
| User approval | Exact install, download, network and dependency scope approved | BLOCKED |

## Approval required

A separate approval must identify the target machine, chosen platform, exact workload/model, destination, allowed artifacts/domains, storage budget, dependency changes, privilege level, network policy and rollback scope. Until then, source analysis and documentation only.
