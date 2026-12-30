"""Loopback URL policy and liveness redaction tests; no network access."""
import unittest
from tools.unsloth.host_qualification.capture_openapi import is_loopback_url
from tools.unsloth.host_qualification.probe_liveness import redact_liveness


class CaptureUrlPolicyTests(unittest.TestCase):
    def test_accepts_loopback_only_for_allowlisted_paths(self):
        self.assertTrue(is_loopback_url("http://127.0.0.1:8000/openapi.json"))
        self.assertTrue(is_loopback_url("http://[::1]:8000/openapi.json"))
        self.assertTrue(is_loopback_url("http://localhost:8000/openapi.json"))
        self.assertFalse(is_loopback_url("http://127.0.0.1:8000/api/health"))
        self.assertTrue(is_loopback_url("http://127.0.0.1:8000/api/liveness",
                                        allowed_paths=("/api/liveness",)))

    def test_rejects_remote_or_ambiguous_urls(self):
        for url in (
            "https://example.com/openapi.json",
            "http://192.0.2.1:8000/openapi.json",
            "http://localhost:8000/openapi.json?token=secret",
            "http://user:pass@localhost:8000/openapi.json",
            "file:///tmp/openapi.json",
        ):
            with self.subTest(url=url):
                self.assertFalse(is_loopback_url(url))

    def test_liveness_redacts_owner_and_instance_identifiers(self):
        payload = {"status": "alive", "desktop_owner": "private-user",
                   "studio_root_id": "private-id", "service": "Unsloth UI Backend"}
        redacted = redact_liveness(payload)
        self.assertEqual(redacted, {"status": "alive", "service": "Unsloth UI Backend"})
