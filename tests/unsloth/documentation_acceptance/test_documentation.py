"""Offline Markdown checks; Python standard library only."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
SCOPES = (
    ROOT / "tests/unsloth",
    ROOT / "tools/unsloth",
    ROOT / "evidence/unsloth/qualification",
    ROOT / "work-orders/unsloth",
)
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)


def slugify(heading):
    value = re.sub(r"[*_~]", "", heading).strip().lower()
    value = re.sub(r"[^\w\- ]", "", value)
    return re.sub(r"\s+", "-", value)


def heading_anchors(markdown):
    seen, anchors = {}, set()
    for heading in HEADING_RE.findall(markdown):
        base = slugify(heading)
        count = seen.get(base, 0)
        anchors.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return anchors


def duplicate_headings(markdown):
    headings = [slugify(h) for h in HEADING_RE.findall(markdown)]
    return sorted({h for h in headings if headings.count(h) > 1})


def markdown_links(markdown):
    return [m.group(1).strip().split()[0].strip("<>") for m in LINK_RE.finditer(markdown)]


def check_relative_link(source, target):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return True, ""
    if not parsed.path:
        if parsed.fragment and unquote(parsed.fragment) not in heading_anchors(source.read_text(encoding="utf-8")):
            return False, f"missing anchor {target}"
        return True, ""
    resolved = (source.parent / unquote(parsed.path)).resolve()
    if not resolved.exists():
        return False, f"missing target {target}"
    if parsed.fragment and resolved.is_file() and resolved.suffix.lower() in {".md", ".markdown"}:
        if unquote(parsed.fragment) not in heading_anchors(resolved.read_text(encoding="utf-8")):
            return False, f"missing anchor {target}"
    return True, ""


class MarkdownAcceptanceTests(unittest.TestCase):
    def test_duplicate_heading_helper(self):
        self.assertEqual(duplicate_headings("# Alpha\n## Alpha\n"), ["alpha"])

    def test_anchor_helper(self):
        self.assertIn("present", heading_anchors("# Present\n"))
        self.assertNotIn("absent", heading_anchors("# Present\n"))

    def test_same_file_anchor_is_checked(self):
        source = ROOT / "tests/unsloth/documentation_acceptance/README.md"
        self.assertFalse(check_relative_link(source, "#missing")[0])

    def test_scoped_markdown_is_nonempty(self):
        docs = [p for scope in SCOPES if scope.exists() for p in scope.rglob("*.md")]
        self.assertTrue(docs)
        for path in docs:
            with self.subTest(path=path):
                self.assertTrue(path.read_text(encoding="utf-8").strip())

    def test_scoped_relative_links_and_anchors_resolve(self):
        docs = [p for scope in SCOPES if scope.exists() for p in scope.rglob("*.md")]
        failures = []
        for source in docs:
            for target in markdown_links(source.read_text(encoding="utf-8")):
                ok, reason = check_relative_link(source, target)
                if not ok:
                    failures.append(f"{source.relative_to(ROOT)}: {reason}")
        self.assertEqual(failures, [])

    def test_new_documents_have_no_duplicate_headings(self):
        paths = [
            ROOT / "tests/unsloth/documentation_acceptance/README.md",
            ROOT / "tests/unsloth/api_contract/README.md",
            ROOT / "tests/unsloth/security/README.md",
            ROOT / "tools/unsloth/host_qualification/README.md",
            ROOT / "evidence/unsloth/qualification/local-api-discovery.md",
            ROOT / "evidence/unsloth/qualification/api-contract-validation.md",
        ]
        for path in paths:
            with self.subTest(path=path):
                self.assertEqual(duplicate_headings(path.read_text(encoding="utf-8")), [])

    def test_qualification_work_order_required_sections(self):
        body = (ROOT / "work-orders/unsloth/qualification-004-test-record.md").read_text(encoding="utf-8")
        for section in ("## Repository identity", "## Status", "## Evidence", "## Limitations"):
            self.assertIn(section, body)
