# Unsloth Release Verification

Pinned release: v0.1.944-beta  
Full source commit: 286bf614d873407cbeff6c5cd54a4abe1c7eedd6  
Research date: 2026-12-30

## GitHub verification

GitHub release API returned tag v0.1.944-beta, release name “Meet Unsloth Creative Studio”, publication 2026-12-30T13:15:14Z, draft=false, prerelease=false, immutable=false, target commit 286bf614d873407cbeff6c5cd54a4abe1c7eedd6.

GitHub commit API returned the same full SHA and verification.verified=true, reason=valid. This verifies the Git commit signature according to GitHub; it does not verify desktop binaries or future downloads.

## Release assets and GitHub-reported SHA-256

| Asset | Bytes | SHA-256 |
|---|---:|---|
| latest.json | 7,600 | 6e156b8c0daeb4ddf6fda9e94cd52b8add75f89b58531d41e10e5983bb4eb273 |
| Unsloth-Desktop-ARM64.app.tar.gz | 30,286,544 | db89867323b3b5dd94b94fc5e5d7dfd695fac8c042910062d3fbecb4e1e3938a |
| Unsloth-Desktop-Linux.AppImage | 186,292,728 | 0f7c6557b66db2f2e4b3e14d8b4b1d2a70248b50a778d681af1c13b87dc25db7 |
| Unsloth-Desktop-MacOS.dmg | 30,498,032 | c33a055ebf88ecbc38ac267db65d9d695edf190c0940cc665b498ddebc602e4c |
| Unsloth-Desktop-Ubuntu-ARM64.deb | 31,921,186 | 9556e6384f0519982d3403f3802f4dfce548afc26e84e14e5c06ff43e92d2ef3 |
| Unsloth-Desktop-Ubuntu.deb | 32,166,534 | 5f7f9f1cda683aa68fe32ea76212c6e4b9fe611a88bed150f555dd6aca27b2a7 |
| Unsloth-Desktop-Windows-ARM64.exe | 29,659,024 | 40d94ff6f014ad66f817db1b23493adf759fcad4a0c1f998730b9e4d46e298fb |
| Unsloth-Desktop-Windows-x64.exe | 30,249,280 | ac47a7d9e3df381978f0745ec0bf6fc1acb1ac9977e6e0ff0a8ab9e704be31b2 |
| Unsloth-Desktop-Windows.exe | 60,070,512 | 8eda39d9896b3da48ca2925bcc13c8c115167f68697bc88bade773c389f2255b |

These are GitHub API-provided asset digests, not hashes recomputed from downloaded bytes. No assets were downloaded. Binary signature validation and hash recomputation remain NOT RUN.

## Interpretation

- The release API reports prerelease=false even though the tag includes “beta”; preserve both facts.
- immutable=false; release metadata does not establish an immutable release.
- Commit signature is verified; desktop binary signatures are not independently verified.
- Pin this source for investigation; do not auto-update to mutable main.
- Before installation, obtain explicit approval, download only the selected platform artifact, recompute SHA-256, compare the digest and inspect publisher/signature metadata.

Sources: https://api.github.com/repos/unslothai/unsloth/releases/tags/v0.1.944-beta ; https://api.github.com/repos/unslothai/unsloth/commits/286bf614d873407cbeff6c5cd54a4abe1c7eedd6

Acceptance: release identity and commit signature SOURCE-VERIFIED; asset digests SOURCE-VERIFIED as GitHub-reported; local hash recomputation, binary signature validation, installation and runtime tests NOT RUN.


## Auxiliary release: Windows-signed-files

GitHub releases API also lists Windows-signed-files, published 2026-12-30T04:35:08Z, target_commitish=main, prerelease=false. It contains 344 ZIP assets totaling 9,558,123,890 bytes, plus signed_files.json and SOURCES.md; GitHub reports SHA-256 digests for all assets. Its release notes explicitly state it is not an Unsloth application release or installer. It supplies signed copies of Windows libraries for Smart App Control systems.

Pinned source unsloth/_windows_signed_files.py only activates when Windows Smart App Control is enabled and UNSLOTH_SIGNED_FILES is not disabled. It fetches signed_files.json over HTTPS, checks downloaded archive SHA-256 against the manifest, checks old and new library hashes, and verifies the PE replacement is the original file plus certificate data only. The manifest itself is not independently signed by this code and the auxiliary release targets mutable main. This is not a reproducible app dependency pin. No signed library assets were downloaded or locally verified.
