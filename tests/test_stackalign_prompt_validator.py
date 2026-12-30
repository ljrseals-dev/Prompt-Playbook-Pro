"""Unit tests for StackAlign prompt validator structure and invariants."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_stackalign_prompts.py"

class PromptValidatorTests(unittest.TestCase):
    def test_expected_prompt_collection_exists(self):
        prompt_dir = SCRIPT.parents[1] / "prompts" / "stackalign"
        names = {p.name for p in prompt_dir.glob("*.md")}
        self.assertEqual(len(names), 15)
        self.assertIn("01-master-conductor.md", names)
        self.assertIn("12-release-acceptance.md", names)
        self.assertIn("13-agent-contract.md", names)

    def test_required_security_contracts_are_present(self):
        prompt_dir = SCRIPT.parents[1] / "prompts" / "stackalign"
        combined = "\n".join(p.read_text(encoding="utf-8") for p in prompt_dir.glob("*.md"))
        for token in ("read-only", "fail closed", "AlmaLinux 9", "Rocky Linux 9",
                      "M7", "FTP", "llm-models", "INSUFFICIENT_EVIDENCE"):
            self.assertIn(token.lower(), combined.lower())

if __name__ == "__main__":
    unittest.main()
