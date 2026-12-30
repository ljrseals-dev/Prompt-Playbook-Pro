"""Static safety checks for the host inventory and local schema capture tools."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOST = ROOT / "tools/unsloth/host_qualification"


class HostQualificationSafetyTests(unittest.TestCase):
    def test_inventory_uses_read_only_contract(self):
        source = (HOST / "inventory.py").read_text(encoding="utf-8")
        self.assertIn("read-only", source)
        self.assertNotIn("os.environ[", source)
        self.assertNotIn("shell=True", source)
        self.assertNotIn("pip install", source.lower())

    def test_capture_restricts_loopback_and_disables_redirect_and_proxy(self):
        for name in ("capture_openapi.py", "probe_liveness.py"):
            source = (HOST / name).read_text(encoding="utf-8")
            with self.subTest(tool=name):
                self.assertIn("is_loopback_url", source)
                self.assertIn("NoRedirect", source)
                self.assertIn("ProxyHandler({})", source)
                self.assertIn('method="GET"', source)
                self.assertNotIn("shell=True", source)

    def test_platform_collectors_do_not_capture_command_line_arguments(self):
        for name in ("linux.py", "windows.py", "macos.py"):
            source = (HOST / "platforms" / name).read_text(encoding="utf-8")
            with self.subTest(platform=name):
                self.assertNotIn("CommandLine", source)
                self.assertNotIn("Environment", source)
