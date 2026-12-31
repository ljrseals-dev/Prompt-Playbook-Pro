#!/usr/bin/env python3
"""Deterministic, dependency-free validation for version 2 engineering work orders.

Supported input: UTF-8 JSON documents matching schemas/work-order.schema.json.
YAML and executable/configuration formats are deliberately not loaded.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SHA_RE = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
BRANCH_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]{0,239}$")
ID_RE = re.compile(r"^[A-Z0-9][A-Z0-9-]{2,127}$")
STATUSES = {"PLANNED", "IMPLEMENTED", "WRITTEN — NOT COMPILED/RUN", "NOT RUN", "BLOCKED", "FAILED", "PASSED", "PASSED_WITH_LIMITATIONS", "INSUFFICIENT_EVIDENCE", "REVIEW_REQUIRED"}
PLACEHOLDERS = re.compile(r"(?:TODO|TBD|CHANGEME|INSERT[_ -]|YOUR[_ -]|<[^>]+>|\[fill in\])", re.I)
DANGEROUS = re.compile(r"(?:rm\s+-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*\s+\S+|git\s+push\b[^\n]*--force(?:-with-lease)?|force[- ]push|drop\s+(?:database|schema|table)\b|wipe\s+(?:all|the)\s+(?:data|disk)|mkfs(?:\.[a-z0-9]+)?|dd\s+if=|format\s+(?:the\s+)?disk|delete\s+all\s+(?:files|data))", re.I)
APPROVAL = re.compile(r"(?:explicit\s+(?:operator|human)\s+approval|separate\s+operator\s+authorization|approved\s+change\s+request)", re.I)
REQUIRED = ("schema_version", "work_order_id", "objective", "target_repository", "baseline_sha", "target_branch", "parent_pr", "dependencies", "allowed_files", "allowed_operations", "explicit_exclusions", "security_boundaries", "implementation", "tests", "acceptance_criteria", "evidence_requirements", "rollback_recovery", "completion_report")


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)


def validate_document(data, source="<input>"):
    errors = []
    if not isinstance(data, dict):
        return [f"{source}: top-level JSON value must be an object"]
    missing = [key for key in REQUIRED if key not in data]
    errors.extend(f"{source}: missing mandatory field: {key}" for key in missing)
    if missing:
        return errors
    allowed_keys = set(REQUIRED)
    unknown = sorted(set(data) - allowed_keys)
    errors.extend(f"{source}: unsupported field: {key}" for key in unknown)
    if not isinstance(data.get("parent_pr"), (int, type(None))) or isinstance(data.get("parent_pr"), bool) or (isinstance(data.get("parent_pr"), int) and data["parent_pr"] < 1):
        errors.append(f"{source}: parent_pr must be a positive integer or null")
    for key in ("allowed_files", "allowed_operations", "explicit_exclusions", "security_boundaries", "implementation", "acceptance_criteria", "rollback_recovery", "completion_report"):
        value = data.get(key)
        if isinstance(value, list) and any(not isinstance(item, str) or not item.strip() for item in value):
            errors.append(f"{source}: {key} must contain only non-empty strings")
    if not isinstance(data.get("dependencies"), list) or any(not isinstance(item, str) for item in data.get("dependencies", [])):
        errors.append(f"{source}: dependencies must be an array of work-order IDs")
    if not isinstance(data.get("tests"), list):
        errors.append(f"{source}: tests must be an array")
    if not isinstance(data.get("evidence_requirements"), list):
        errors.append(f"{source}: evidence_requirements must be an array")
    if data.get("schema_version") != "2.0":
        errors.append(f"{source}: schema_version must be '2.0'")
    if not isinstance(data["work_order_id"], str) or not ID_RE.fullmatch(data["work_order_id"]):
        errors.append(f"{source}: invalid work_order_id")
    if not isinstance(data["target_repository"], str) or not REPO_RE.fullmatch(data["target_repository"]):
        errors.append(f"{source}: invalid target_repository")
    if not isinstance(data["baseline_sha"], str) or not SHA_RE.fullmatch(data["baseline_sha"]):
        errors.append(f"{source}: baseline_sha must be a full 40- or 64-character immutable revision")
    if not isinstance(data["target_branch"], str) or not BRANCH_RE.fullmatch(data["target_branch"]) or ".." in data["target_branch"]:
        errors.append(f"{source}: invalid target_branch")
    for key in ("dependencies", "allowed_files", "allowed_operations", "explicit_exclusions", "security_boundaries", "implementation", "tests", "acceptance_criteria", "evidence_requirements", "rollback_recovery", "completion_report"):
        if not isinstance(data[key], list):
            errors.append(f"{source}: {key} must be an array")
        elif key != "dependencies" and not data[key]:
            errors.append(f"{source}: {key} must not be empty")
    if isinstance(data["tests"], list):
        for index, test in enumerate(data["tests"]):
            if not isinstance(test, dict) or not isinstance(test.get("command"), str) or len(test.get("command", "")) < 3 or not isinstance(test.get("purpose"), str) or len(test.get("purpose", "")) < 8:
                errors.append(f"{source}: tests[{index}] requires a concrete command and purpose")
    if isinstance(data["evidence_requirements"], list):
        for index, item in enumerate(data["evidence_requirements"]):
            if not isinstance(item, dict) or item.get("status") not in STATUSES:
                errors.append(f"{source}: evidence_requirements[{index}] has an invalid status")
                continue
            if item["status"] == "PASSED":
                if not SHA_RE.fullmatch(str(item.get("commit_sha", ""))) or not item.get("command") or not item.get("result"):
                    errors.append(f"{source}: PASSED evidence_requirements[{index}] requires commit_sha, command, and result")
    # Strong acceptance language must be backed by matching PASSED evidence.
    evidence = data["evidence_requirements"] if isinstance(data["evidence_requirements"], list) else []
    valid_evidence = [item for item in evidence if isinstance(item, dict) and item.get("status") in {"PASSED", "PASSED_WITH_LIMITATIONS"} and SHA_RE.fullmatch(str(item.get("commit_sha", ""))) and item.get("command") and item.get("result")]
    claim_rules = (
        (re.compile(r"\bproduction[- ]ready\b", re.I), ("release", "security", "runtime", "host")),
        (re.compile(r"\bhost[- ]verified\b|\bhost verified\b", re.I), ("host",)),
        (re.compile(r"\bruntime[- ]verified\b|\bruntime verified\b", re.I), ("runtime",)),
        (re.compile(r"\bsecurity[- ]verified\b|\bsecurity verified\b", re.I), ("security",)),
        (re.compile(r"\bcertified\b", re.I), ("certification",)),
    )
    for criterion in data["acceptance_criteria"] if isinstance(data["acceptance_criteria"], list) else []:
        if not isinstance(criterion, str):
            continue
        for pattern, required_kinds in claim_rules:
            if pattern.search(criterion):
                kinds = {str(item.get("kind", "")).lower() for item in valid_evidence}
                if not all(any(required in kind for kind in kinds) for required in required_kinds):
                    errors.append(f"{source}: unsupported acceptance claim lacks matching PASSED evidence: {criterion}")
                break
    all_text = list(_strings(data))
    for text in all_text:
        if PLACEHOLDERS.search(text):
            errors.append(f"{source}: placeholder text is not acceptable evidence or instruction")
            break
    if any(DANGEROUS.search(text) for text in all_text):
        joined = "\n".join(all_text)
        if not APPROVAL.search(joined):
            errors.append(f"{source}: unbounded destructive operation lacks explicit operator approval boundary")
    # Destructive operations must never be granted as an unqualified permission.
    for operation in data["allowed_operations"] if isinstance(data["allowed_operations"], list) else []:
        if isinstance(operation, str) and DANGEROUS.search(operation) and not APPROVAL.search(operation):
            errors.append(f"{source}: destructive allowed operation must name its approval boundary")
    # Contradiction guard: unrestricted execution cannot coexist with deny/no-execution constraints.
    normalized = " ".join(all_text).lower()
    grants = any(x in normalized for x in ("unrestricted command execution", "execute any command", "all operations are authorized"))
    denies = any(x in normalized for x in ("no command execution", "commands are not authorized", "execution is prohibited"))
    if grants and denies:
        errors.append(f"{source}: contradictory execution permissions")
    if isinstance(data.get("dependencies"), list) and data["work_order_id"] in data["dependencies"]:
        errors.append(f"{source}: work order cannot depend on itself")
    return sorted(set(errors))


def validate_paths(paths):
    errors, documents, ids = [], [], {}
    for path in sorted((Path(p) for p in paths), key=lambda p: str(p)):
        try:
            raw = path.read_text(encoding="utf-8")
            data = json.loads(raw)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: cannot safely parse UTF-8 JSON: {exc.__class__.__name__}")
            continue
        doc_errors = validate_document(data, str(path))
        errors.extend(doc_errors)
        if isinstance(data, dict) and isinstance(data.get("work_order_id"), str):
            if data["work_order_id"] in ids:
                errors.append(f"{path}: duplicate work_order_id {data['work_order_id']}")
            ids[data["work_order_id"]] = path
            documents.append(data)
    graph = {d["work_order_id"]: [x for x in (d.get("dependencies") if isinstance(d.get("dependencies"), list) else []) if isinstance(x, str)] for d in documents}
    for node, deps in graph.items():
        for dep in deps:
            if dep not in graph:
                errors.append(f"{ids[node]}: unresolved dependency reference: {dep}")
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            errors.append(f"dependency cycle detected at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                visit(dep)
        visiting.remove(node)
        visited.add(node)
    for node in sorted(graph):
        visit(node)
    return sorted(set(errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="JSON work-order files; defaults to **/*.work-order.json under work-orders/")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository root")
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit deterministic JSON")
    args = parser.parse_args(argv)
    paths = args.paths or [str(p) for p in sorted((args.root / "work-orders").rglob("*.work-order.json"))]
    errors = validate_paths(paths)
    result = {"schema_version": "2.0", "checked_files": len(paths), "status": "FAILED" if errors else "PASSED", "errors": errors}
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
