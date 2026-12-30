"""Dependency-free structural checks for playbook and work-order documentation."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    json_files = sorted((ROOT / "prompts").rglob("work-order.json"))
    if not json_files:
        print("No prompt work-order JSON files in this documentation-only change; JSON check skipped")
    for path in json_files:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise SystemExit(f"{path}: top-level JSON value must be an object")
        if not data.get("schema_version") or not data.get("work_order_id"):
            raise SystemExit(f"{path}: schema_version and work_order_id are required")
        print(f"JSON OK: {path.relative_to(ROOT)}")
    md_files = sorted((ROOT / "work-orders").rglob("*.md"))
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        first = next((line for line in text.splitlines() if line.strip()), "")
        if not first.startswith("# "):
            raise SystemExit(f"{path}: first non-empty line must be a level-1 heading")
        print(f"Markdown heading OK: {path.relative_to(ROOT)}")
    print(f"Validated {len(json_files)} work-order JSON files and {len(md_files)} work-order Markdown files")


if __name__ == "__main__":
    main()
