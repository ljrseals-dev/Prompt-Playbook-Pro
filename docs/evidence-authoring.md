# Evidence record authoring

Use `schemas/evidence-record.schema.json` for typed evidence records. Store records as UTF-8 JSON files named `*.evidence.json` beneath `evidence/records/`.

Run the dependency-free validator:

```sh
python scripts/validate_evidence.py --root . --json
python -m unittest discover -s tests -p 'test_*validator.py' -v
```

Allowed states are `PLANNED`, `IMPLEMENTED`, `WRITTEN — NOT COMPILED/RUN`, `NOT RUN`, `BLOCKED`, `FAILED`, `PASSED`, `PASSED_WITH_LIMITATIONS`, `INSUFFICIENT_EVIDENCE`, and `REVIEW_REQUIRED`.

A passed record requires an exact commit SHA, command, exit code 0, result and environment. A timestamp must be timezone-aware. Model provenance records require a pinned upstream revision, artifact SHA-256 and license state. Licensing records require source and decision. CI evidence requires workflow and run ID. Benchmarks require workload, metric, unit, environment, repetitions, median and raw-result reference. Privacy records require consent basis, retention and deletion procedure. Failure-injection and rollback records require expected and observed behavior.

The example record is intentionally `NOT RUN`; it is not test evidence. Hashes prove byte identity, not authenticity, licensing or scientific validity. The validator does not establish that an evidence claim is truthful; CI, source inspection and independent review remain necessary.
