# Model Qualification Manifest Schema

**Status:** WRITTEN — NOT COMPILED/RUN. This is a normative field specification, not a JSON Schema validated by a validator.

## Required manifest

| Field | Type | Requirement |
|---|---|---|
| `manifest_version` | string | Schema version |
| `provider` | object | Provider ID, source repository, source commit, product version, binary SHA-256 |
| `model` | object | Repository, immutable revision, architecture, task, quantization, context length |
| `files` | array | Relative path, byte length, SHA-256, format, role for every required file |
| `license` | object | License identifier, license text revision/hash, URL, restrictions, territory and review decision |
| `runtime` | object | Runtime name/version, native libraries, dependency lock digest |
| `platform` | object | OS/version, architecture, CPU, RAM, GPU, VRAM, driver and accelerator versions |
| `workload` | object | Operation, input/output formats, resolution/duration/frame/sample constraints, concurrency |
| `provenance` | object | Source URL, acquisition timestamp, publisher, signature algorithm/key identity/result |
| `resource_budget` | object | Disk/RAM/VRAM limits, timeout, queue and concurrency limits |
| `qualification` | object | Evidence class, test IDs, verdict, limitations, approver/work-order |
| `consent` | object or null | Required only for voice/identity workflows; authorization record reference and scope |

## Validation rules

- All SHA-256 values are exactly 64 hexadecimal characters.
- Model revision must be immutable; floating refs are rejected.
- Every required file has its own hash; a directory-level hash is not a substitute.
- License review must be explicit; unknown license blocks use.
- Signature verification must identify trusted key and exact artifact binding.
- `LOCALLY VERIFIED` requires linked passing test records with matching platform/runtime/model identities.
- `COMMUNITY-REPORTED` never satisfies local qualification.
- Missing host or model details are `INSUFFICIENT EVIDENCE`, not inferred from model size.
- Consent must be valid for the specific voice, purpose, user and time window; revocation invalidates future use.

## Example status vocabulary

`SOURCE-CONFIRMED`, `UPSTREAM-DOCUMENTED`, `COMMUNITY-REPORTED`, `LOCALLY VERIFIED`, `UNSUPPORTED`, `UNKNOWN`, `INSUFFICIENT EVIDENCE`, `BLOCKED — USER APPROVAL REQUIRED`.

No actual model manifest has been admitted or validated.
