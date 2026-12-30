"""Linux metadata collection using procfs/sysfs and fixed read-only queries."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path


def _read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _query(args, timeout=3.0):
    try:
        result = subprocess.run(args, capture_output=True, text=True,
                                timeout=timeout, check=False)
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def _relevant_processes(raw):
    keywords = ("unsloth", "studio", "python", "uvicorn", "llama", "mlx", "vllm")
    result = []
    for line in raw.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2 and parts[0].isdigit():
            name = Path(parts[1]).name[:120]
            if any(word in name.lower() for word in keywords):
                result.append({"pid": int(parts[0]), "name": name})
    return result[:100]


def _os_release():
    data = {}
    for line in _read_text("/etc/os-release").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key] = value.strip().strip('"')
    return data.get("PRETTY_NAME") or data.get("NAME"), data.get("VERSION_ID")


def collect():
    cpuinfo = _read_text("/proc/cpuinfo")
    model = next((line.split(":", 1)[1].strip() for line in cpuinfo.splitlines()
                  if line.lower().startswith(("model name", "hardware")) and ":" in line), None)
    flags_line = next((line.split(":", 1)[1].strip() for line in cpuinfo.splitlines()
                       if line.lower().startswith(("flags", "features")) and ":" in line), "")
    flags = sorted(set(flags_line.split())) if flags_line else None
    meminfo = _read_text("/proc/meminfo")
    match = re.search(r"^MemTotal:\s+(\d+)\s+kB", meminfo, re.M)
    ram = int(match.group(1)) * 1024 if match else None
    gpus = []
    for device in Path("/sys/class/drm").glob("card[0-9]*/device"):
        vendor = _read_text(str(device / "vendor")).strip()
        metadata = _read_text(str(device / "uevent")).strip()
        if vendor or metadata:
            gpus.append({"vendor_id": vendor or None, "device_metadata": metadata[:300] or None})
    lspci = _query(["lspci", "-mm", "-nn"])
    display_devices = [line for line in lspci.splitlines()
                       if any(tag in line.lower() for tag in
                              ("vga compatible controller", "3d controller", "display controller"))]
    if display_devices:
        gpus.append({"pci_display_devices": display_devices[:8]})
    nvidia = _query(["nvidia-smi", "--query-gpu=name,memory.total,driver_version",
                     "--format=csv,noheader,nounits"])
    if nvidia:
        gpus.append({"nvidia_smi": nvidia.splitlines()[:8]})
    processes = _relevant_processes(_query(["ps", "-eo", "pid=,comm="]))
    os_name, os_version = _os_release()
    return {"os_name": os_name, "os_version": os_version,
            "cpu": {"model": model, "instruction_flags": flags},
            "ram_total_bytes": ram, "gpu": gpus or None,
            "processes": processes or None,
            "measurement_notes": "GPU model/VRAM/driver data depends on available read-only system tools."}
