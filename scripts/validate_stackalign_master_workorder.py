#!/usr/bin/env python3
"""Deterministic structural and safety-contract checks for the StackAlign master work order."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "work-orders" / "STACKALIGN-MASTER-COMPLETION-001.md"
BASELINE = re.compile(r"(?im)^\*\*Baseline:\*\*\s+\`main\`\s+at\s+\`([0-9a-f]{40})\`(?:\s|$)")
BRANCH = re.compile(r"(?im)^\*\*Branch convention:\*\*\s+\`stackalign/[a-z0-9-]+-<scope>\`\s*$")
REQUIRED_HEADINGS = (
    "# StackAlign — Master Autonomous Engineering Work Orders",
    "## 1. Authority and trust",
    "## 2. Platform contract",
    "## 3. Required agent work-order envelope",
    "## 4. Master work streams and dependency order",
    "## 5. CI and test contract",
    "## 6. PR and branch contract",
    "## 7. Release gate",
    "## 8. Current execution record",
)
REQUIRED_CONTRACTS = (
    "ljrseals-dev/StackAlign", "explicit operator authorization",
    "read-only inspection is the default", "tested rollback path",
    "INSUFFICIENT_EVIDENCE", "NOT RUN", "no telemetry",
    "no automatic network bootstrap", "M7 self-update remains manual-only",
    "FTP daemon", "llm-models", "make security", "make lint",
    "make headers", "make test", "independent acceptance review",
)


def validate_text(text):
    errors = []
    for item in REQUIRED_HEADINGS:
        if item not in text:
            errors.append(f"missing required heading: {item}")
    if not BASELINE.search(text):
        errors.append("missing or invalid immutable main baseline SHA")
    if not BRANCH.search(text):
        errors.append("missing StackAlign branch convention")
    lowered = text.lower()
    for item in REQUIRED_CONTRACTS:
        if item.lower() not in lowered:
            errors.append(f"missing required contract: {item}")
    if not re.search(r"(?im)^\s*\d+\.\s+Rollback/recovery procedure for any permitted mutation\.$", text):
        errors.append("required agent envelope omits rollback/recovery")
    if re.search(r"(?im)^\s*(?:TODO|TBD|CHANGEME)\b", text):
        errors.append("unresolved placeholder marker")
    if not text.endswith("\n"):
        errors.append("document must end with newline")
    return sorted(set(errors))


def main():
    try:
        text = DOCUMENT.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"STACKALIGN MASTER WORK-ORDER QA: FAIL ({exc.__class__.__name__})")
        return 1
    errors = validate_text(text)
    if errors:
        print("STACKALIGN MASTER WORK-ORDER QA: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("STACKALIGN MASTER WORK-ORDER QA: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
