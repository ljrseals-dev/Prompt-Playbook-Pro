# Work-order schema and validator guide

## Supported format

Version 2 work orders are UTF-8 JSON documents named `*.work-order.json`. The validator intentionally does not load YAML, Python, shell, or other executable/configuration formats. JSON parsing is performed with the Python standard library; no dependency installation is required.

The normative schema is `schemas/work-order.schema.json`. A complete starter document is `work-orders/templates/master.work-order.json`.

## Required contract

Every work order declares identity, objective, target repository, immutable baseline SHA, target branch, parent PR/dependencies, allowed files and operations, exclusions, security boundaries, implementation, test commands, acceptance criteria, evidence requirements, rollback/recovery and completion-report fields.

Use one work-order file per independently reviewable unit. Dependencies must resolve to another work-order ID in the same validation set. Cycles and self-dependencies fail.

## Run

```sh
python scripts/validate_work_orders.py --root . --json
python -m unittest discover -s tests -p 'test_work_order_validator.py' -v
```

Pass explicit files to validate a selected set:

```sh
python scripts/validate_work_orders.py work-orders/templates/master.work-order.json
```

The validator emits deterministic JSON with `PASSED` or `FAILED`, checked-file count and sorted errors. A mandatory failure returns exit status 1.

## Evidence states

Allowed states are `PLANNED`, `IMPLEMENTED`, `WRITTEN — NOT COMPILED/RUN`, `NOT RUN`, `BLOCKED`, `FAILED`, `PASSED`, `PASSED_WITH_LIMITATIONS`, `INSUFFICIENT_EVIDENCE`, and `REVIEW_REQUIRED`.

A `PASSED` evidence item must include a full immutable commit SHA, exact command and non-empty result. This structural rule does not authenticate the source of the result or prove that the command ran; reviewers and CI must independently inspect the evidence.

## Security limits

The validator rejects placeholders, malformed repository/branch/revision identifiers, missing rollback/test/evidence fields, unresolved dependencies, dependency cycles, contradictory execution permissions, unsupported high-confidence acceptance claims, and unbounded destructive operations. Destructive permissions require an explicit operator-approval boundary. High-confidence claims such as production readiness, host verification, runtime verification, security verification or certification require matching PASSED evidence records with a commit SHA, command and result.

This is deterministic prompt/work-order QA, not a sandbox, authorization engine, source-code security scanner, or proof of runtime acceptance. Do not treat a passing document as permission to perform an operation.
