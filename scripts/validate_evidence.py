"""Deterministic validation for typed evidence records; standard library only."""
import argparse
from datetime import datetime
import json
import re
import sys
from pathlib import Path

SHA = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$")
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
STATUSES = {"PLANNED", "IMPLEMENTED", "WRITTEN — NOT COMPILED/RUN", "NOT RUN", "BLOCKED", "FAILED", "PASSED", "PASSED_WITH_LIMITATIONS", "INSUFFICIENT_EVIDENCE", "REVIEW_REQUIRED"}
KINDS = {"repository_state", "commit_identity", "ci_execution", "test_result", "build_result", "runtime_acceptance", "security_review", "model_provenance", "licensing", "performance_benchmark", "privacy_consent", "failure_injection", "rollback_verification"}
BASE = {"schema_version", "evidence_id", "kind", "status", "repository", "branch", "commit_sha", "timestamp", "command", "exit_code", "result", "environment", "artifact_sha256", "artifact_uri", "source_uri", "upstream_revision", "license_status", "license_identifier", "decision", "workload", "repetitions", "median", "raw_result_uri", "metric", "unit", "workflow", "run_id", "consent_basis", "retention_policy", "deletion_procedure", "test_case", "expected", "observed", "outcome", "reviewer", "reviewer_independent", "limitations"}
CONDITIONAL = {
    "model_provenance": ("source_uri", "upstream_revision", "artifact_sha256", "license_status"),
    "licensing": ("source_uri", "license_identifier", "decision"),
    "performance_benchmark": ("environment", "workload", "metric", "unit", "repetitions", "median", "raw_result_uri"),
    "ci_execution": ("workflow", "run_id"),
    "privacy_consent": ("consent_basis", "retention_policy", "deletion_procedure"),
    "failure_injection": ("test_case", "expected", "observed", "outcome"),
    "rollback_verification": ("test_case", "expected", "observed", "outcome"),
}


def validate_record(record, source="<record>"):
    errors = []
    if not isinstance(record, dict):
        return [f"{source}: evidence record must be a JSON object"]
    required = ("schema_version", "evidence_id", "kind", "status", "repository", "branch", "timestamp")
    for key in required:
        if key not in record:
            errors.append(f"{source}: missing mandatory field: {key}")
    for key in sorted(set(record) - BASE):
        errors.append(f"{source}: unsupported field: {key}")
    if errors:
        return sorted(set(errors))
    if record["schema_version"] != "1.0":
        errors.append(f"{source}: schema_version must be '1.0'")
    if not isinstance(record["evidence_id"], str) or not re.fullmatch(r"EVD-[A-Z0-9-]{3,120}", record["evidence_id"]):
        errors.append(f"{source}: invalid evidence_id")
    if not isinstance(record["kind"], str) or record["kind"] not in KINDS:
        errors.append(f"{source}: invalid evidence kind")
    if not isinstance(record["status"], str) or record["status"] not in STATUSES:
        errors.append(f"{source}: invalid evidence status")
    if not isinstance(record["repository"], str) or not REPO.fullmatch(record["repository"]):
        errors.append(f"{source}: repository must use owner/name form")
    if not isinstance(record["branch"], str) or not record["branch"].strip():
        errors.append(f"{source}: branch is required")
    try:
        stamp = datetime.fromisoformat(str(record["timestamp"]).replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp.utcoffset() is None:
            errors.append(f"{source}: timestamp must include a timezone")
    except ValueError:
        errors.append(f"{source}: timestamp must be valid ISO-8601 date-time")
    if isinstance(record["status"], str) and record["status"] in {"PASSED", "PASSED_WITH_LIMITATIONS"}:
        if not SHA.fullmatch(str(record.get("commit_sha", ""))):
            errors.append(f"{source}: passed evidence requires full immutable commit_sha")
        for key in ("command", "result", "environment"):
            if not isinstance(record.get(key), str) or not record[key].strip():
                errors.append(f"{source}: passed evidence requires non-empty {key}")
        if not isinstance(record.get("exit_code"), int) or isinstance(record.get("exit_code"), bool) or record["exit_code"] != 0:
            errors.append(f"{source}: passed evidence requires exit_code 0")
    if "artifact_sha256" in record and not SHA256.fullmatch(str(record["artifact_sha256"])):
        errors.append(f"{source}: artifact_sha256 must be 64 hexadecimal characters")
    if "license_status" in record and (not isinstance(record["license_status"], str) or record["license_status"] not in {"VERIFIED", "REVIEW_REQUIRED", "REJECTED", "UNKNOWN"}):
        errors.append(f"{source}: invalid license_status")
    if "decision" in record and (not isinstance(record["decision"], str) or record["decision"] not in {"APPROVED", "REVIEW_REQUIRED", "REJECTED", "UNKNOWN"}):
        errors.append(f"{source}: invalid licensing decision")
    if "outcome" in record and (not isinstance(record["outcome"], str) or record["outcome"] not in {"PASS", "FAIL", "INCONCLUSIVE"}):
        errors.append(f"{source}: invalid failure/rollback outcome")
    if "reviewer_independent" in record and not isinstance(record["reviewer_independent"], bool):
        errors.append(f"{source}: reviewer_independent must be boolean")
    if "limitations" in record and (not isinstance(record["limitations"], list) or any(not isinstance(x, str) or not x.strip() for x in record["limitations"])):
        errors.append(f"{source}: limitations must be an array of non-empty strings")
    if record["status"] == "PASSED_WITH_LIMITATIONS" and not record.get("limitations"):
        errors.append(f"{source}: PASSED_WITH_LIMITATIONS requires explicit limitations")
    if record["status"] == "FAILED":
        if not isinstance(record.get("result"), str) or not record["result"].strip():
            errors.append(f"{source}: FAILED evidence requires a result")
        if not isinstance(record.get("exit_code"), int) or isinstance(record.get("exit_code"), bool) or record["exit_code"] == 0:
            errors.append(f"{source}: FAILED evidence requires a non-zero exit_code")
    if record["status"] == "INSUFFICIENT_EVIDENCE" and not record.get("limitations"):
        errors.append(f"{source}: INSUFFICIENT_EVIDENCE requires limitations")
    if record["kind"] == "model_provenance":
        for key in CONDITIONAL["model_provenance"]:
            if not record.get(key):
                errors.append(f"{source}: model_provenance requires {key}")
        if record.get("artifact_sha256") and not SHA256.fullmatch(str(record["artifact_sha256"])):
            errors.append(f"{source}: artifact_sha256 must be 64 hexadecimal characters")
    if record["kind"] == "ci_execution":
        for key in CONDITIONAL["ci_execution"]:
            if not isinstance(record.get(key), str) or not record[key].strip():
                errors.append(f"{source}: ci_execution requires {key}")
    if record["kind"] == "licensing":
        for key in CONDITIONAL["licensing"]:
            if not record.get(key):
                errors.append(f"{source}: licensing requires {key}")
    if record["kind"] == "performance_benchmark":
        for key in CONDITIONAL["performance_benchmark"]:
            if key not in record or record[key] in (None, ""):
                errors.append(f"{source}: performance_benchmark requires {key}")
        if not isinstance(record.get("repetitions"), int) or isinstance(record.get("repetitions"), bool) or record["repetitions"] < 1:
            errors.append(f"{source}: repetitions must be a positive integer")
        if not isinstance(record.get("median"), (int, float)) or isinstance(record.get("median"), bool) or record["median"] < 0:
            errors.append(f"{source}: median must be a non-negative number")
    if record["kind"] == "privacy_consent":
        for key in CONDITIONAL["privacy_consent"]:
            if not isinstance(record.get(key), str) or not record[key].strip():
                errors.append(f"{source}: privacy_consent requires {key}")
    if isinstance(record["kind"], str) and record["kind"] in {"failure_injection", "rollback_verification"}:
        for key in CONDITIONAL[record["kind"]]:
            if not isinstance(record.get(key), str) or not record[key].strip():
                errors.append(f"{source}: {record['kind']} requires {key}")
    if record.get("reviewer_independent") is True and not record.get("reviewer"):
        errors.append(f"{source}: independent review evidence requires reviewer identity")
    return sorted(set(errors))


def validate_paths(paths):
    errors = []
    seen_ids = set()
    for path in sorted((Path(p) for p in paths), key=lambda p: str(p)):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: cannot safely parse UTF-8 JSON: {exc.__class__.__name__}")
            continue
        errors.extend(validate_record(data, str(path)))
        if isinstance(data, dict) and isinstance(data.get("evidence_id"), str):
            if data["evidence_id"] in seen_ids:
                errors.append(f"{path}: duplicate evidence_id {data['evidence_id']}")
            seen_ids.add(data["evidence_id"])
    return sorted(set(errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="evidence JSON records")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)
    paths = args.paths or [str(p) for p in sorted((args.root / "evidence" / "records").rglob("*.evidence.json"))]
    errors = validate_paths(paths)
    result = {"schema_version": "1.0", "checked_files": len(paths), "status": "FAILED" if errors else "PASSED", "errors": errors}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":") if args.as_json else None, indent=None if args.as_json else 2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
