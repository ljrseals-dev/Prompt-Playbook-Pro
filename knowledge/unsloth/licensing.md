# Licensing and Provenance

## Technical explanation
Upstream `pyproject.toml` identifies the Unsloth Python package license as Apache-2.0. This says nothing about separately downloaded model weights, datasets, voices, audio, images, code bundled from other projects or generated output terms.

## Sources
- https://github.com/unslothai/unsloth/blob/286bf614d873407cbeff6c5cd54a4abe1c7eedd6/pyproject.toml
- Individual model cards and license files (to be pinned per model)

## Example
Create one record per model/dataset/voice/runtime artifact: publisher, repository, revision, license text/hash, use restrictions, attribution, source URL, file hashes and approval state.

## Failure conditions
Missing license, conflicting license, unclear commercial use, prohibited redistribution, unknown source voice rights.

## Security
A SHA-256 digest establishes byte identity only, not authenticity, safety, ownership or permission.

## Acceptance
All selected artifacts have reviewed licenses and provenance; unresolved artifacts remain blocked.