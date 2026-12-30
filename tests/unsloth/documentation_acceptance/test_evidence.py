"""Evidence-envelope and manifest shape checks."""
import hashlib
import re
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PINNED_SOURCE = "286bf614d873407cbeff6c5cd54a4abe1c7eedd6"
VALID_STATUSES = {
    "VERIFIED", "SOURCE-CONFIRMED", "IMPLEMENTED",
    "WRITTEN — NOT COMPILED/RUN", "NOT RUN", "INSUFFICIENT EVIDENCE",
    "NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED",
    "BLOCKED — USER APPROVAL REQUIRED", "UNAVAILABLE", "DISABLED",
    "UNSUPPORTED", "UNVERIFIED", "RUNTIME-OBSERVED", "SCHEMA-VERIFIED",
}
UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")
REVISION_RE = re.compile(r"^(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})$")
PLACEHOLDER_DIGESTS = {
    "0123456789abcdef" * 4,
    "abcdef0123456789" * 4,
    "deadbeef" * 8,
    "cafebabe" * 8,
    "feedface" * 8,
}


def valid_sha256(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", value):
        return False
    normalized = value.lower()
    if len(set(normalized)) == 1 or normalized in PLACEHOLDER_DIGESTS:
        return False
    for width in range(1, 33):
        if 64 % width == 0 and normalized == normalized[:width] * (64 // width):
            return False
    return True


def validate_evidence_record(record):
    if not isinstance(record, dict):
        return ["record must be an object"]
    required = ("record_id", "timestamp_utc", "source_revision", "status", "evidence")
    errors = [f"missing {key}" for key in required if not record.get(key)]
    timestamp = record.get("timestamp_utc", "")
    if timestamp:
        if not UTC_RE.fullmatch(timestamp):
            errors.append("invalid UTC timestamp")
        else:
            try:
                parsed = datetime.fromisoformat(timestamp[:-1] + "+00:00")
                if parsed.utcoffset() is None:
                    errors.append("invalid UTC timestamp")
            except ValueError:
                errors.append("invalid UTC timestamp")
    revision = record.get("source_revision", "")
    if revision:
        if revision.lower() in {"unknown", "todo", "tbd", "latest", "main"}:
            errors.append("source revision is not immutable")
        elif not REVISION_RE.fullmatch(revision):
            errors.append("invalid source revision format")
        elif len(set(revision.lower())) == 1:
            errors.append("placeholder source revision")
    if record.get("status") and record["status"] not in VALID_STATUSES:
        errors.append("invalid status")
    if record.get("status") == "VERIFIED" and not record.get("runtime_observed"):
        errors.append("unsupported verification claim")
    digests = record.get("sha256", [])
    if not isinstance(digests, list):
        errors.append("sha256 must be a list")
        digests = []
    for digest in digests:
        if not valid_sha256(digest):
            errors.append("invalid or placeholder SHA-256")
    if len(digests) != len(set(digests)):
        errors.append("duplicate SHA-256")
    if not isinstance(record.get("evidence"), (str, list, dict)):
        errors.append("evidence must be text, list or object")
    elif not record.get("evidence"):
        errors.append("missing evidence")
    return errors


class EvidenceAcceptanceTests(unittest.TestCase):
    def test_valid_fixture(self):
        record = {"record_id": "fixture-001", "timestamp_utc": "2026-12-30T00:00:00Z",
                  "source_revision": "286bf614d873407cbeff6c5cd54a4abe1c7eedd6",
                  "status": "NOT RUN", "evidence": ["fixture only"],
                  "sha256": [hashlib.sha256(b"fixture artifact").hexdigest()]}
        self.assertEqual(validate_evidence_record(record), [])

    def test_invalid_fixture_is_rejected(self):
        record = {"record_id": "fixture-002", "timestamp_utc": "",
                  "source_revision": "main", "status": "PASS",
                  "evidence": [], "sha256": ["<hash>"]}
        errors = validate_evidence_record(record)
        for expected in ("missing timestamp_utc", "missing evidence", "invalid status",
                         "source revision is not immutable", "invalid or placeholder SHA-256"):
            self.assertIn(expected, errors)

    def test_invalid_calendar_date_and_revision_shape_are_rejected(self):
        record = {"record_id": "fixture-date", "timestamp_utc": "2026-99-99T25:61:61Z",
                  "source_revision": "not-a-commit", "status": "NOT RUN", "evidence": ["fixture"]}
        errors = validate_evidence_record(record)
        self.assertIn("invalid UTC timestamp", errors)
        self.assertIn("invalid source revision format", errors)

    def test_unsupported_verified_claim_is_rejected(self):
        record = {"record_id": "fixture-003", "timestamp_utc": "2026-12-30T00:00:00Z",
                  "source_revision": "286bf614d873407cbeff6c5cd54a4abe1c7eedd6",
                  "status": "VERIFIED", "evidence": ["source inspection only"]}
        self.assertIn("unsupported verification claim", validate_evidence_record(record))

    def test_placeholder_or_repeated_hash_is_rejected(self):
        for digest in ("0" * 64, "0123456789abcdef" * 4, "deadbeef" * 8):
            with self.subTest(digest=digest):
                record = {"record_id": "fixture-004", "timestamp_utc": "2026-12-30T00:00:00Z",
                          "source_revision": "286bf614d873407cbeff6c5cd54a4abe1c7eedd6",
                          "status": "NOT RUN", "evidence": ["fixture"], "sha256": [digest]}
                self.assertTrue(validate_evidence_record(record))

    def test_qualification_record_has_required_fields(self):
        body = (ROOT / "work-orders/unsloth/qualification-004-test-record.md").read_text(encoding="utf-8")
        for field in ("Timestamp (UTC)", "Source revision", "Status", "Evidence", "Limitations"):
            self.assertIn(field, body)
        self.assertIn("NOT RUN", body)
        self.assertIn("8e4e10f92a3f3f4a23ee316050b8bda41799986d", body)

    def test_source_revision_references_are_consistent(self):
        paths = (
            ROOT / "evidence/unsloth/qualification/local-api-discovery.md",
            ROOT / "evidence/unsloth/qualification/route-reconciliation.md",
            ROOT / "evidence/unsloth/qualification/no-torch-verification.md",
        )
        revisions = set()
        for path in paths:
            body = path.read_text(encoding="utf-8")
            revisions.update(re.findall(r"unslothai/unsloth@([0-9a-f]{40})", body))
        self.assertEqual(revisions, {PINNED_SOURCE})

    def test_manifest_schema_has_required_identity_and_governance_fields(self):
        body = (ROOT / "evidence/unsloth/qualification/model-manifest-record.schema.md").read_text(encoding="utf-8").lower()
        for field in ("model_id", "repository", "revision", "sha-256", "file inventory",
                      "license status", "runtime compatibility", "verification state"):
            self.assertIn(field, body)
