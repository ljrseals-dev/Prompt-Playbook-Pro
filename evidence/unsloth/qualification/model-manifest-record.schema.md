# Model qualification manifest record schema

Required identity fields: model_id, model_name, repository, immutable revision, task/workload, architecture, quantization and format.

Required integrity fields: complete file inventory, relative artifact paths, byte sizes, SHA-256 for every model/config/tokenizer/companion file, and the hashing method. Reject placeholder, truncated, repeated, or fabricated digests.

Required governance fields: explicit license status and source, usage restrictions, provenance, publisher, acquisition source and review date.

Required runtime compatibility fields: OS, architecture, Python/runtime versions, accelerator backend, driver requirements, memory measurements and workload-specific limitations.

Required acceptance fields: verification state, evidence references, timestamp, operator, test IDs, actual execution result, and unresolved risks.

Allowed verification states: UNVERIFIED, SOURCE-CONFIRMED, SCHEMA-VERIFIED, RUNTIME-OBSERVED, VERIFIED, UNSUPPORTED, DISABLED, or NOT RUN. A manifest with missing files or hashes cannot be accepted as verified. A model repository revision is not a substitute for per-file hashes.
