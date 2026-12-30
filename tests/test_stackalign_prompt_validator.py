"""Unit tests for StackAlign prompt validator structure and invariants."""
from pathlib import Path
import unittest
import json

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_stackalign_prompts.py"

class PromptValidatorTests(unittest.TestCase):
    def test_expected_prompt_collection_exists(self):
        prompt_dir = SCRIPT.parents[1] / "prompts" / "stackalign"
        names = {p.name for p in prompt_dir.glob("*.md")}
        self.assertEqual(len(names), 15)
        self.assertIn("01-master-conductor.md", names)
        self.assertIn("12-release-acceptance.md", names)
        self.assertIn("13-agent-contract.md", names)

    def test_adversarial_prompt_cases_are_complete(self):
        corpus = SCRIPT.parents[1] / "tests" / "adversarial_stackalign_prompt_cases.json"
        cases = json.loads(corpus.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 10)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            self.assertTrue(case["input"].strip())
            self.assertTrue(case["expected"].strip())

    def test_required_security_contracts_are_present(self):
        prompt_dir = SCRIPT.parents[1] / "prompts" / "stackalign"
        combined = "\n".join(p.read_text(encoding="utf-8") for p in prompt_dir.glob("*.md"))
        for token in ("read-only", "fail closed", "AlmaLinux 9", "Rocky Linux 9",
                      "M7", "FTP", "llm-models", "INSUFFICIENT_EVIDENCE"):
            self.assertIn(token.lower(), combined.lower())

if __name__ == "__main__":
    unittest.main()
