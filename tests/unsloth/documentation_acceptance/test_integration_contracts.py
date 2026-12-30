"""Provider isolation and target protection checks."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


class IntegrationContractTests(unittest.TestCase):
    def test_provider_contract_has_independent_offline_auth_boundary(self):
        body = (ROOT / "evidence/unsloth/adapter-contract-v1.md").read_text(encoding="utf-8").lower()
        for phrase in ("independent", "offline", "authentication", "filmtool", "cryptnode"):
            self.assertIn(phrase, body)

    def test_targets_remain_read_only_candidates(self):
        for name in ("filmtool", "lux", "5-senses-hearings", "cryptnode"):
            path = ROOT / f"evidence/unsloth/integration-readiness/{name}.md"
            with self.subTest(target=name):
                self.assertTrue(path.exists())
                body = path.read_text(encoding="utf-8").lower()
                self.assertTrue(any(x in body for x in (
                    "not integrated", "read-only", "not modified", "target repository untouched"
                )))

    def test_no_implicit_auth_or_privilege_inheritance(self):
        body = (ROOT / "evidence/unsloth/qualification/integration-contract.md").read_text(encoding="utf-8").lower()
        for phrase in ("no implicit authentication inheritance", "no privilege inheritance",
                       "offline behavior must be explicit", "independent adapter boundary"):
            self.assertIn(phrase, body)
