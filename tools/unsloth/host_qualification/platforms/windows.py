"""Windows metadata collection through non-elevated PowerShell CIM queries."""
from __future__ import annotations

import json
import subprocess


def _powershell(script):
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
            capture_output=True, text=True, timeout=6, check=False,
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def collect():
    script = (
        "$ProgressPreference='SilentlyContinue'; "
        "$c=Get-CimInstance Win32_Processor | Select-Object -First 1 Name,NumberOfCores,NumberOfLogicalProcessors; "
        "$m=Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory; "
        "$g=Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion; "
        "$p=Get-Process | Where-Object { $_.ProcessName -match 'unsloth|studio|python|uvicorn|llama|mlx|vllm' } | Select-Object -First 100 Id,ProcessName; "
        "[pscustomobject]@{cpu=$c;memory=$m;gpu=@($g);processes=@($p)} | ConvertTo-Json -Depth 4 -Compress"
    )
    raw = _powershell(script)
    if not raw:
        return {"status": "unavailable: PowerShell CIM query failed"}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return {"status": "unavailable: CIM output could not be parsed"}
    return {
        "cpu": data.get("cpu"),
        "ram_total_bytes": (data.get("memory") or {}).get("TotalPhysicalMemory"),
        "gpu": data.get("gpu") or None,
        "processes": [{"pid": p.get("Id"), "name": p.get("ProcessName")}
                      for p in data.get("processes", [])],
        "measurement_notes": "AdapterRAM can be incomplete or capped; corroborate VRAM before qualification.",
    }
