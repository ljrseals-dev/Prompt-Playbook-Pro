# StackAlign Engineering Prompt Framework

**Collection:** STACKALIGN-PROMPTS 1.0.0  
**Primary repository:** `ljrseals-dev/StackAlign`  
**Companion work order:** `STACKALIGN-MASTER-COMPLETION-001`  
**Prompt-Playbook-Pro baseline:** `acc99ac372cc3d8c3daec0418fad2c89806c3d29`  
**StackAlign baseline observed 2026-12-30:** `721d86936278b92eac9c34aee3ef26982f1a48c1`

This is a documentation and prompt-quality collection. It does not itself implement StackAlign features, grant host access, or authorize privileged actions.

## Prompt catalog

| ID | File | Scope |
|---|---|---|
| STACKALIGN-MASTER-CONDUCTOR | 01-master-conductor.md | Program orchestration and evidence ledger |
| STACKALIGN-REPOSITORY-RECONNAISSANCE | 02-reconnaissance.md | Mainline, history, branches, PRs, architecture |
| STACKALIGN-CONFIG-INTEGRITY | 03-config-integrity.md | Schema, parser, path trust, atomic writes |
| STACKALIGN-BACKUP-RECOVERY | 04-backup-recovery.md | Backup completeness and proven restoration |
| STACKALIGN-SECURITY-ARCHITECTURE | 05-security-architecture.md | Privilege, isolation, secrets, supply chain |
| STACKALIGN-HOSTING-LIFECYCLE | 06-hosting-lifecycle.md | Nginx/Apache plan and lifecycle |
| STACKALIGN-TLS-LIFECYCLE | 07-tls-lifecycle.md | ACME, certificate ownership, renewal |
| STACKALIGN-OPERATIONAL-EVIDENCE | 08-operational-evidence.md | Diagnostics and capability evidence |
| STACKALIGN-INDEPENDENT-SECURITY-REVIEW | 09-independent-review.md | Adversarial independent review |
| STACKALIGN-FALSIFICATION-HARNESS | 10-falsification-harness.md | Negative and failure-injection testing |
| STACKALIGN-PR-ACCEPTANCE | 11-pr-acceptance.md | Exact-head PR gate |
| STACKALIGN-RELEASE-ACCEPTANCE | 12-release-acceptance.md | Release-readiness gate |

## Program work order

See [PPP-STACKALIGN-AUTONOMOUS-ENGINEERING-001](../../work-orders/PPP-STACKALIGN-AUTONOMOUS-ENGINEERING-001.md) for reconciliation, validation, safety and completion gates.

## Use

1. Run reconnaissance against the latest GitHub `main`.
2. The conductor creates a unique specialist work order using the contract in `13-agent-contract.md`.
3. Execute P0 before P1; P2 remains blocked until P0/P1 acceptance.
4. Run prompt QA using `python3 scripts/validate_stackalign_prompts.py`.
5. Keep every capability in its evidence state; never infer verification from prose.

## Status vocabulary

- `PROMPT_AUTHORED`: text exists.
- `PROMPT_VALIDATED`: automated structural checks and adversarial prompt tests pass.
- `IMPLEMENTATION_EXECUTED`: the assigned code change exists at an identified commit.
- `IMPLEMENTATION_TESTED`: required tests ran against that exact commit.
- `INDEPENDENTLY_ACCEPTED`: independent reviewer accepted the evidence and residual risk.

These are separate states and must not be collapsed.

## Current known reconciliation anchors

- StackAlign PR #122: configuration validation/path-integrity slice; draft; recorded CI run `52703140029` passed at recorded head `950ebd66f80170178951f989a2db6dd9ef7de3cd`. Not real-host verified; independent review pending.
- StackAlign PR #123: baseline/inventory documentation; draft; Markdown lint and independent review were recorded NOT RUN/pending.
- Prompt-Playbook-Pro PR #4: prior master work-order document; draft and not merged at the observed reconciliation.
- Prompt-Playbook-Pro PR #5: separate Hearings/MiniCPM-o collection; draft and not merged at the observed reconciliation.

Re-fetch all PRs, refs, and CI before relying on these anchors. The current observed StackAlign main SHA is `721d86936278b92eac9c34aee3ef26982f1a48c1`; treat it as a timestamped observation, not a permanent pin.
## Companion repository reconciliation

Prompt-Playbook-Pro main includes PR #5 (merge commit `e0388e76d33d42bb840e16c0422292766800d3f1`). This is a documentation-only companion-repository update; no StackAlign application repository was modified. Re-run the prompt QA workflow on the current PR merge ref before integration.


## Companion repository integration refresh

Prompt-Playbook-Pro main now includes PR #5, PR #10 and PR #7; latest main SHA at this note is `06cb46441a9d0c0afab36e606d3fd021c48dced4`. No StackAlign application repository was modified. Re-run StackAlign prompt QA against the current PR merge ref before integration.
