# Host inventory schema 1.0

The report is JSON emitted to stdout. Collection is best-effort and read-only.

| Field | Meaning |
|---|---|
| schema_version | Inventory schema version |
| collection_mode | Fixed safety description |
| os.system/release/version | Platform-provided OS identity |
| os.machine/architecture | Architecture and bitness |
| python.version/implementation | Active Python interpreter |
| runtimes | Installed distribution metadata only; no module imports |
| disk.capacity_bytes/available_bytes | Home filesystem capacity without disclosing its path |
| platform_measurements.cpu | CPU model and instruction flags where readable |
| platform_measurements.ram_total_bytes | Installed system RAM where available |
| platform_measurements.gpu | Vendor/device/driver data from read-only sources |
| platform_measurements.processes | PID and executable name only; no arguments or usernames |

Unknown values are null or explicitly unavailable. Missing data is not zero. VRAM is distinct from system RAM and must not be inferred from it. CPU flags may be incomplete. Process enumeration is a snapshot and may race with process lifecycle.

No username, home-directory path, environment variable, token, command-line argument or file content is included. The utility does not persist or upload the report.
