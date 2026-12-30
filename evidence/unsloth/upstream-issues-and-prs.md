# Upstream Issues and Pull Requests — Snapshot 2026-12-30

This is a dated snapshot from GitHub's upstream API. Open issues and PRs are not proof that the pinned release contains a fix. Recheck status before choosing a newer source revision.

## Latest application releases

The latest application release in the GitHub releases list was v0.1.944-beta, published 2026-12-30T13:15:14Z, with release API prerelease=false and target commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6. Prior releases include v0.1.943-beta (2026-12-28, prerelease=false), v0.1.942-beta (2026-12-24, prerelease=false), v0.1.941-beta (2026-12-23, prerelease=true), v0.1.940-beta (2026-12-21, prerelease=false), v0.1.939-beta (2026-12-19, prerelease=false). Preserve tag suffix and GitHub prerelease flag as separate facts.

## Auxiliary Windows signed-library release

Release tag Windows-signed-files, published 2026-12-30T04:35:08Z, targets mutable main (not a pinned source commit). It contains 344 ZIP assets totaling 9,558,123,890 bytes, plus signed_files.json and SOURCES.md; GitHub reports SHA-256 digests for all assets. Release notes state it is not an Unsloth version or installer: it supplies signed copies of Windows libraries for Smart App Control systems.

Pinned source unsloth/_windows_signed_files.py:
- Checks Windows Smart App Control registry state and UNSLOTH_SIGNED_FILES opt-out.
- Does nothing on systems where Smart App Control is off.
- Downloads the signed_files.json manifest over HTTPS and caches it for 24 hours.
- Verifies downloaded ZIP archive SHA-256 against manifest.
- Verifies the original installed file hash and replacement file hash.
- Checks PE structure to ensure the replacement is byte-for-byte the original library plus the certificate table; it rejects other code changes.
- Uses only the standard library and can be disabled with UNSLOTH_SIGNED_FILES=0.

The manifest is fetched over HTTPS and its archive hashes are checked, but the manifest itself is not independently signed by this code. The release targets mutable main, so do not treat this release as a reproducible dependency pin. This path is conditional on Smart App Control and should be tested only on an approved Windows host.

## Open issues relevant to integration

| Issue | Subject | Why it matters |
|---|---|---|
| #28668 | Multiple inflight/queued requests but only one llama-server slot used | Queue admission and parallel throughput; reported on Windows 11, RTX 3060 12 GB, CPU backend |
| #28654 | Downloaded embedding GGUF quant not recognized; UI expects F16 | Model inventory/cache recognition and quantization selection |
| #28299 | KV cache invalidation reloads long conversations | Chat latency and long-context stability |
| #28524 | Model loading appears to use SSD/offload unexpectedly | Disk usage, offload behavior and memory planning |

## Open PRs that may address these reports or adjacent risks

| PR | Subject | Snapshot state / test note |
|---|---|---|
| #28745 | Client max_tokens no longer leaves other llama-server slots idle; fixes #28668 | Open, not merged. Description reports a real Studio test on Windows 11 with RTX 3050 4 GB; trade-off: reservation is an estimate, shared KV cache can fill |
| #28744 | Recognize downloaded embedding quant instead of incorrectly requiring F16; fixes #28654 | Open, not merged. Description reports real Studio test on Windows 11 RTX 3050 and scratch HF cache |
| #28741 | Update should not replace an existing working PyTorch with newer xformers-compatible version | Open, not merged. Relevant to full training profile and dependency update safety |
| #28738 | Windows Auto load reduces GPU placement when RAM plus pagefile cannot back it | Open, not merged. Relevant to memory planning and Windows GPU loading |

## Engineering consequences

- Do not pin an integration to unmerged PR heads.
- Model queue and cancellation tests need realistic concurrent requests.
- Model inventory must distinguish repository identity, quantization, shards and actual cache files.
- Benchmark long-context reload and disk offload; do not report performance from single-turn chat alone.
- Training install/update tests must assert existing PyTorch version/backend is preserved unless an explicit upgrade was authorized.
- Windows memory compatibility must include commit/pagefile, not just VRAM.

Sources:
- https://github.com/unslothai/unsloth/releases
- https://github.com/unslothai/unsloth/issues/28668
- https://github.com/unslothai/unsloth/issues/28654
- https://github.com/unslothai/unsloth/issues/28299
- https://github.com/unslothai/unsloth/issues/28524
- https://github.com/unslothai/unsloth/pull/28745
- https://github.com/unslothai/unsloth/pull/28744
- https://github.com/unslothai/unsloth/pull/28741
- https://github.com/unslothai/unsloth/pull/28738

Acceptance: snapshot source-verified on 2026-12-30. Issue resolution, PR merge status after this snapshot and fixes in released artifacts must be rechecked before deployment.
