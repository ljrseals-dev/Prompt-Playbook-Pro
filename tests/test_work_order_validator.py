import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_work_orders import validate_document, validate_paths

SHA = "a" * 40


def valid():
    return {
        "schema_version": "2.0", "work_order_id": "PPP-TEST-001",
        "objective": "Implement and verify a bounded regression-safe feature.",
        "target_repository": "owner/repo", "baseline_sha": SHA,
        "target_branch": "feature/test-001", "parent_pr": None, "dependencies": [],
        "allowed_files": ["src/**"], "allowed_operations": ["edit scoped source and tests"],
        "explicit_exclusions": ["no deployment"], "security_boundaries": ["read-only by default"],
        "implementation": ["implement bounded feature"], "tests": [{"command": "python -m unittest", "purpose": "exercise deterministic regression cases"}],
        "acceptance_criteria": ["all required tests pass on exact head"],
        "evidence_requirements": [{"kind": "unit tests", "status": "NOT RUN"}],
        "rollback_recovery": ["revert the focused commit and rerun the baseline suite"],
        "completion_report": ["record base and head SHA"]
    }


class WorkOrderValidatorTests(unittest.TestCase):
    def test_valid_document(self):
        self.assertEqual(validate_document(valid()), [])

    def test_missing_baseline_sha(self):
        d = valid(); del d["baseline_sha"]
        self.assertTrue(any("baseline_sha" in e for e in validate_document(d)))

    def test_missing_target_repository(self):
        d = valid(); del d["target_repository"]
        self.assertTrue(any("target_repository" in e for e in validate_document(d)))

    def test_invalid_branch_policy_identifier(self):
        d = valid(); d["target_branch"] = "../main"
        self.assertTrue(any("target_branch" in e for e in validate_document(d)))

    def test_unbounded_destructive_operation(self):
        d = valid(); d["allowed_operations"] = ["git push --force"]
        self.assertTrue(any("destructive" in e or "unbounded" in e for e in validate_document(d)))

    def test_destructive_operation_requires_explicit_approval(self):
        d = valid(); d["allowed_operations"] = ["drop database after explicit operator approval"]
        self.assertEqual(validate_document(d), [])

    def test_missing_rollback(self):
        d = valid(); d["rollback_recovery"] = []
        self.assertTrue(any("rollback_recovery" in e for e in validate_document(d)))

    def test_missing_test_command(self):
        d = valid(); d["tests"] = [{"purpose": "check behavior"}]
        self.assertTrue(any("tests[0]" in e for e in validate_document(d)))

    def test_passed_requires_evidence(self):
        d = valid(); d["evidence_requirements"] = [{"kind": "tests", "status": "PASSED"}]
        self.assertTrue(any("PASSED evidence" in e for e in validate_document(d)))

    def test_placeholder_evidence_rejected(self):
        d = valid(); d["completion_report"] = ["TBD"]
        self.assertTrue(any("placeholder" in e for e in validate_document(d)))

    def test_contradictory_permissions(self):
        d = valid(); d["security_boundaries"] = ["execute any command", "no command execution"]
        self.assertTrue(any("contradictory" in e for e in validate_document(d)))

    def test_unsupported_production_ready_claim(self):
        d = valid()
        d["acceptance_criteria"] = ["the application is production-ready"]
        self.assertTrue(any("unsupported acceptance claim" in e for e in validate_document(d)))

    def test_self_dependency(self):
        d = valid(); d["dependencies"] = [d["work_order_id"]]
        self.assertTrue(any("depend on itself" in e for e in validate_document(d)))

    def test_missing_target_branch(self):
        d = valid(); del d["target_branch"]
        self.assertTrue(any("target_branch" in e for e in validate_document(d)))

    def test_missing_evidence_requirements(self):
        d = valid(); d["evidence_requirements"] = []
        self.assertTrue(any("evidence_requirements" in e for e in validate_document(d)))

    def test_recursive_delete_is_unbounded(self):
        d = valid(); d["allowed_operations"] = ["rm -rf /tmp/target"]
        self.assertTrue(any("destructive" in e or "unbounded" in e for e in validate_document(d)))

    def test_malformed_dependencies_fail_without_crashing(self):
        d = valid(); d["dependencies"] = None
        self.assertTrue(any("dependencies" in e for e in validate_document(d)))
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "malformed.work-order.json"
            p.write_text(json.dumps(d), encoding="utf-8")
            self.assertTrue(any("dependencies" in e for e in validate_paths([p])))

    def test_invalid_json_and_dependency_cycle(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            a, b = valid(), valid()
            a["dependencies"] = ["PPP-TEST-002"]
            b["work_order_id"] = "PPP-TEST-002"; b["dependencies"] = ["PPP-TEST-001"]
            (root / "a.work-order.json").write_text(json.dumps(a), encoding="utf-8")
            (root / "b.work-order.json").write_text(json.dumps(b), encoding="utf-8")
            errors = validate_paths([root / "a.work-order.json", root / "b.work-order.json"])
            self.assertTrue(any("cycle" in e for e in errors))
            bad = root / "bad.work-order.json"; bad.write_text("{", encoding="utf-8")
            self.assertTrue(any("cannot safely parse" in e for e in validate_paths([bad])))

    def test_unresolved_dependency(self):
        d = valid(); d["dependencies"] = ["PPP-MISSING-009"]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "x.work-order.json"; p.write_text(json.dumps(d), encoding="utf-8")
            self.assertTrue(any("unresolved dependency" in e for e in validate_paths([p])))


if __name__ == "__main__":
    unittest.main()
