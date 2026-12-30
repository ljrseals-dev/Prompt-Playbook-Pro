"""Loopback URL policy tests; no network access."""
import unittest
from tools.unsloth.host_qualification.capture_openapi import is_loopback_url


class CaptureUrlPolicyTests(unittest.TestCase):
    def test_accepts_loopback_only(self):
        self.assertTrue(is_loopback_url("http://127.0.0.1:8000/openapi.json"))
        self.assertTrue(is_loopback_url("http://[::1]:8000/openapi.json"))
        self.assertTrue(is_loopback_url("http://localhost:8000/openapi.json"))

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
