"""macOS metadata collection using read-only system utilities."""
from __future__ import annotations

import json
import subprocess


def _query(args, timeout=5.0):
    try:
        result = subprocess.run(args, capture_output=True, text=True,
                                timeout=timeout, check=False)
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def collect():
    cpu = _query(["sysctl", "-n", "machdep.cpu.brand_string"]) or None
    features = _query(["sysctl", "-n", "machdep.cpu.features"])
    leaf7 = _query(["sysctl", "-n", "machdep.cpu.leaf7_features"])
    flags = sorted(set((features + " " + leaf7).split())) or None
    ram_raw = _query(["sysctl", "-n", "hw.memsize"])
    ram = int(ram_raw) if ram_raw.isdigit() else None
    display = _query(["system_profiler", "SPDisplaysDataType", "-json"], timeout=8.0)
    try:
        gpu = json.loads(display).get("SPDisplaysDataType") if display else None
    except json.JSONDecodeError:
        gpu = None
    raw = _query(["ps", "-axo", "pid=,comm="])
    keywords = ("unsloth", "studio", "python", "uvicorn", "llama", "mlx", "vllm")
    processes = []
    for line in raw.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2 and parts[0].isdigit():
            name = parts[1].rsplit("/", 1)[-1][:120]
            if any(word in name.lower() for word in keywords):
                processes.append({"pid": int(parts[0]), "name": name})
    name = _query(["sw_vers", "-productName"]) or "macOS"
    version = _query(["sw_vers", "-productVersion"]) or None
    return {"os_name": name, "os_version": version,
            "cpu": {"model": cpu, "instruction_flags": flags},
            "ram_total_bytes": ram, "gpu": gpu, "processes": processes[:100] or None,
            "measurement_notes": "Apple Silicon uses unified memory; dedicated VRAM may not apply."}
