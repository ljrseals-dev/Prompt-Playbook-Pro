import unittest
from scripts.validate_stackalign_master_workorder import validate_text

VALID = """# StackAlign — Master Autonomous Engineering Work Orders
**Primary repository:** \`ljrseals-dev/StackAlign\`
**Baseline:** \`main\` at \`721d86936278b92eac9c34aee3ef26982f1a48c1\`
## 1. Authority and trust
explicit operator authorization
read-only inspection is the default
tested rollback path
## 2. Platform contract
no telemetry
no automatic network bootstrap
M7 self-update remains manual-only
FTP daemon
llm-models
## 3. Required agent work-order envelope
8. Rollback/recovery procedure for any permitted mutation.
## 4. Master work streams and dependency order
**Branch convention:** \`stackalign/p0-config-<scope>\`
## 5. CI and test contract
make security
make lint
make headers
make test
## 6. PR and branch contract
## 7. Release gate
INSUFFICIENT_EVIDENCE
NOT RUN
independent acceptance review
## 8. Current execution record
"""


class StackAlignMasterWorkOrderTests(unittest.TestCase):
    def test_complete_contract_passes(self):
        self.assertEqual(validate_text(VALID), [])

    def test_missing_baseline_sha_fails(self):
        self.assertTrue(any("baseline SHA" in e for e in validate_text(VALID.replace("721d86936278b92eac9c34aee3ef26982f1a48c1", "unknown"))))

    def test_missing_target_repository_fails(self):
        self.assertTrue(any("ljrseals-dev/StackAlign" in e for e in validate_text(VALID.replace("ljrseals-dev/StackAlign", "unknown/repo"))))

    def test_missing_branch_policy_fails(self):
        self.assertTrue(any("branch convention" in e for e in validate_text(VALID.replace("**Branch convention:** \`stackalign/p0-config-<scope>\`\n", ""))))

    def test_missing_approval_boundary_fails(self):
        self.assertTrue(any("explicit operator authorization" in e for e in validate_text(VALID.replace("explicit operator authorization", "authorization"))))

    def test_missing_rollback_fails(self):
        text = VALID.replace("tested rollback path", "untested path").replace("8. Rollback/recovery procedure for any permitted mutation.\n", "")
        self.assertTrue(any("rollback" in e.lower() for e in validate_text(text)))

    def test_missing_test_commands_fails(self):
        text = VALID.replace("make security\n", "").replace("make lint\n", "").replace("make headers\n", "").replace("make test\n", "")
        self.assertTrue(any("make test" in e for e in validate_text(text)))

    def test_missing_evidence_requirements_fails(self):
        text = VALID.replace("INSUFFICIENT_EVIDENCE\n", "").replace("NOT RUN\n", "")
        errors = validate_text(text)
        self.assertTrue(any("INSUFFICIENT_EVIDENCE" in e for e in errors))
        self.assertTrue(any("NOT RUN" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
