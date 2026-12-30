#!/usr/bin/env python3
"""Read-only, non-privileged host inventory. Emits JSON to stdout only."""
from __future__ import annotations

import importlib.metadata
import json
import platform
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    from .platforms import collect_platform
except ImportError:
    from platforms import collect_platform


RUNTIME_DISTRIBUTIONS = (
    "torch", "torchvision", "torchaudio", "llama-cpp-python", "mlx", "mlx-lm",
    "diffusers", "transformers", "unsloth", "fastapi", "uvicorn", "onnxruntime",
    "openvino", "tensorflow", "vllm", "audio-separator",
)


def installed_runtimes():
    found = {}
    for name in RUNTIME_DISTRIBUTIONS:
        try:
            found[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            continue
        except Exception:
            found[name] = "unavailable: metadata query failed"
    return found


def disk_inventory():
    try:
        usage = shutil.disk_usage(Path.home())
        return {"capacity_bytes": usage.total, "available_bytes": usage.free,
                "scope": "filesystem containing the current user's home directory"}
    except Exception as exc:
        return {"status": f"unavailable: {type(exc).__name__}"}


def build_report():
    report = {
        "schema_version": "1.0",
        "collector_version": "1.0",
        "collection_timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "collection_mode": "read-only; non-privileged; no network; no writes",
        "os": {
            "system": platform.system() or None,
            "release": platform.release() or None,
            "machine": platform.machine() or None,
            "architecture": platform.architecture()[0] or None,
        },
        "python": {"version": platform.python_version(),
                   "implementation": platform.python_implementation()},
        "runtimes": installed_runtimes(),
        "disk": disk_inventory(),
    }
    try:
        measurements = collect_platform()
        report["platform_measurements"] = measurements
        if measurements.get("os_name"):
            report["os"]["distribution_name"] = measurements["os_name"]
        if measurements.get("os_version"):
            report["os"]["distribution_version"] = measurements["os_version"]
    except Exception as exc:
        report["platform_measurements"] = {"status": f"unavailable: {type(exc).__name__}"}
    return report


if __name__ == "__main__":
    json.dump(build_report(), sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write(chr(10))
