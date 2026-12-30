"""Security contract documentation tests; no live service calls."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


class SecurityContractTests(unittest.TestCase):
    def test_required_cases_are_documented(self):
        body = (ROOT / "evidence/unsloth/qualification/security-test-results.md").read_text(encoding="utf-8").lower()
        for phrase in ("disabled mcp", "invalid api key", "secret", "filesystem", "path traversal",
                       "untrusted media", "hash mismatch", "unverified update", "resource exhaustion",
                       "cancellation", "orphan", "failed jobs"):
            self.assertIn(phrase, body)

    def test_denial_and_isolation_invariants_are_explicit(self):
        body = (ROOT / "tests/unsloth/security/README.md").read_text(encoding="utf-8").lower()
        for phrase in ("no side effects", "no privilege inheritance", "no network",
                       "no filesystem", "synthetic fixtures", "approval"):
            self.assertIn(phrase, body)
