import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_evidence import validate_record, validate_paths

SHA = "a" * 40


def record():
    return {
        "schema_version": "1.0", "evidence_id": "EVD-TEST-001",
        "kind": "test_result", "status": "NOT RUN",
        "repository": "owner/repo", "branch": "feature/test",
        "timestamp": "2026-12-30T12:00:00Z",
        "limitations": ["not executed"]
    }


class EvidenceValidatorTests(unittest.TestCase):
    def test_planned_record(self):
        self.assertEqual(validate_record(record()), [])

    def test_passed_requires_commit_command_result_environment_and_zero_exit(self):
        d = record()
        d.update(status="PASSED", commit_sha=SHA, command="python -m unittest", result="all tests passed", environment="Python 3.12", exit_code=0)
        self.assertEqual(validate_record(d), [])
        for key in ("commit_sha", "command", "result", "environment", "exit_code"):
            bad = dict(d); bad.pop(key)
            self.assertTrue(any(key in e for e in validate_record(bad)))

    def test_invalid_timestamp_timezone(self):
        d = record(); d["timestamp"] = "2026-12-30T12:00:00"
        self.assertTrue(any("timezone" in e for e in validate_record(d)))

    def test_invalid_commit_hash(self):
        d = record(); d.update(status="PASSED", commit_sha="placeholder", command="pytest", result="ok", environment="linux", exit_code=0)
        self.assertTrue(any("commit_sha" in e for e in validate_record(d)))

    def test_passed_with_limitations_requires_limitations(self):
        d = record(); d.update(status="PASSED_WITH_LIMITATIONS", commit_sha=SHA, command="pytest", result="partial", environment="linux", exit_code=0)
        d.pop("limitations")
        self.assertTrue(any("limitations" in e for e in validate_record(d)))

    def test_failed_requires_nonzero_exit_and_result(self):
        d = record(); d.update(status="FAILED", result="assertion failed", exit_code=1)
        self.assertEqual(validate_record(d), [])

    def test_model_provenance_requires_revision_hash_and_license_state(self):
        d = record(); d["kind"] = "model_provenance"
        self.assertTrue(any("upstream_revision" in e for e in validate_record(d)))
        d.update(source_uri="https://example.invalid/model", upstream_revision="a" * 40, artifact_sha256="b" * 64, license_status="REVIEW_REQUIRED")
        self.assertEqual(validate_record(d), [])

    def test_ci_execution_requires_workflow_and_run_id(self):
        d = record(); d["kind"] = "ci_execution"
        self.assertTrue(any("workflow" in e for e in validate_record(d)))
        d.update(workflow="unit-tests.yml", run_id="123456789")
        self.assertEqual(validate_record(d), [])

    def test_licensing_requires_source_and_decision(self):
        d = record(); d["kind"] = "licensing"
        self.assertTrue(any("license_identifier" in e for e in validate_record(d)))
        d.update(source_uri="https://example.invalid/license", license_identifier="MIT", decision="APPROVED")
        self.assertEqual(validate_record(d), [])

    def test_performance_requires_reproducible_context(self):
        d = record(); d["kind"] = "performance_benchmark"
        self.assertTrue(any("raw_result_uri" in e for e in validate_record(d)))
        d.update(environment="Ubuntu 24.04 Python 3.12", workload="fixture suite", metric="wall-clock duration", unit="seconds", repetitions=5, median=0.25, raw_result_uri="artifact://benchmark.json")
        self.assertEqual(validate_record(d), [])

    def test_privacy_requires_consent_retention_and_deletion(self):
        d = record(); d["kind"] = "privacy_consent"
        self.assertTrue(any("deletion_procedure" in e for e in validate_record(d)))
        d.update(consent_basis="explicit opt-in", retention_policy="30 days", deletion_procedure="delete source and derived records")
        self.assertEqual(validate_record(d), [])

    def test_failure_injection_requires_expected_and_observed(self):
        d = record(); d["kind"] = "failure_injection"
        self.assertTrue(any("expected" in e for e in validate_record(d)))
        d.update(test_case="disk full during write", expected="operation fails without partial state", observed="operation failed and staging removed", outcome="PASS")
        self.assertEqual(validate_record(d), [])

    def test_independent_review_requires_reviewer(self):
        d = record(); d["reviewer_independent"] = True
        self.assertTrue(any("reviewer identity" in e for e in validate_record(d)))

    def test_invalid_kind_and_status_types_fail_without_crashing(self):
        d = record(); d["kind"] = []
        self.assertTrue(any("evidence kind" in e for e in validate_record(d)))
        d = record(); d["status"] = []
        self.assertTrue(any("evidence status" in e for e in validate_record(d)))

    def test_duplicate_evidence_ids_fail(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            a = root / "a.evidence.json"; b = root / "b.evidence.json"
            a.write_text(json.dumps(record()), encoding="utf-8")
            b.write_text(json.dumps(record()), encoding="utf-8")
            self.assertTrue(any("duplicate evidence_id" in e for e in validate_paths([a, b])))

    def test_invalid_optional_enum_fails(self):
        d = record(); d["license_status"] = "UNVERIFIED_BUT_OK"
        self.assertTrue(any("license_status" in e for e in validate_record(d)))

    def test_malformed_json_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.evidence.json"; p.write_text("{", encoding="utf-8")
            self.assertTrue(any("cannot safely parse" in e for e in validate_paths([p])))


if __name__ == "__main__":
    unittest.main()
