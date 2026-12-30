#!/usr/bin/env python3
"""Structural QA for the StackAlign prompt collection; Python standard library only."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts" / "stackalign"
FILES = sorted(PROMPTS.glob("*.md"))
EXPECTED = {
    "01-master-conductor.md", "02-reconnaissance.md", "03-config-integrity.md",
    "04-backup-recovery.md", "05-security-architecture.md", "06-hosting-lifecycle.md",
    "07-tls-lifecycle.md", "08-operational-evidence.md", "09-independent-review.md",
    "10-falsification-harness.md", "11-pr-acceptance.md", "12-release-acceptance.md",
    "13-agent-contract.md", "14-dependency-graph.md", "README.md",
}
errors = []
if {p.name for p in FILES} != EXPECTED:
    errors.append("prompt file inventory differs from expected set")
for path in FILES:
    data = path.read_text(encoding="utf-8")
    if not data.startswith("# "):
        errors.append(f"{path.name}: missing top-level heading")
    if len(data.strip()) < 250:
        errors.append(f"{path.name}: suspiciously short")
    if re.search(r"(?im)^\s*(?:TODO|TBD)(?:\b|:)", data):
        errors.append(f"{path.name}: unresolved TODO/TBD marker")
    if path.name not in {"README.md", "13-agent-contract.md", "14-dependency-graph.md"}:
        lowered = data.lower()
        if not any(term in lowered for term in ("objective", "mission", "role")):
            errors.append(f"{path.name}: missing objective/mission declaration")
        if not any(term in lowered for term in ("evidence", "tests", "review")):
            errors.append(f"{path.name}: missing evidence/test/review requirements")
    if re.search(r"(?im)^\s*(?:source\s+\S+|eval\s+)", data) and path.name != "03-config-integrity.md":
        errors.append(f"{path.name}: suspicious executable shell instruction")
all_text = "\n".join(p.read_text(encoding="utf-8") for p in FILES)
for invariant in ("AlmaLinux 9", "Rocky Linux 9", "M7", "FTP", "llm-models",
                  "INSUFFICIENT_EVIDENCE", "HOST_VERIFIED", "PROMPT_VALIDATED"):
    if invariant.lower() not in all_text.lower():
        errors.append(f"missing collection invariant: {invariant}")
if errors:
    print("STACKALIGN PROMPT QA: FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"STACKALIGN PROMPT QA: PASS ({len(FILES)} Markdown files)")
