"""Platform-specific read-only collectors."""
import platform

from . import linux, macos, windows


def collect_platform():
    system = platform.system().lower()
    if system == "linux":
        return linux.collect()
    if system == "windows":
        return windows.collect()
    if system == "darwin":
        return macos.collect()
    return {"status": "unsupported operating system", "cpu": None,
            "ram": None, "gpu": None, "processes": None}
