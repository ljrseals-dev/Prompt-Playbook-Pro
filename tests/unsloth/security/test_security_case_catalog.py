"""Check required live security test cases without running probes."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CASES = (
    "disabled MCP tool cannot be discovered",
    "disabled MCP tool cannot be invoked directly",
    "invalid API key is rejected",
    "API keys are not exposed in logs",
    "unauthorized filesystem access is rejected",
    "path traversal is rejected",
    "untrusted media metadata cannot become instructions",
    "model hash mismatch is rejected",
    "unverified updates cannot be accepted",
    "resource exhaustion produces a controlled failure",
    "cancellation does not leave orphaned processes",
    "failed jobs do not receive successful verification status",
)


class SecurityCaseCatalogueTests(unittest.TestCase):
    def test_all_required_cases_are_present(self):
        body = (ROOT / "evidence/unsloth/qualification/security-test-results.md").read_text(encoding="utf-8").lower()
        for case in CASES:
            with self.subTest(case=case):
                self.assertIn(case.lower(), body)
