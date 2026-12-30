# Read-only host qualification

Standard-library-only host inventory for Windows, Linux and macOS. It reports available OS, CPU, memory, GPU, driver, disk, Python/runtime and process metadata. It never installs packages, changes environment variables, launches model workloads, writes files, elevates privileges, scans ports, contacts remote hosts, or uploads reports.

Run from the repository root:

    python tools/unsloth/host_qualification/inventory.py

The report is emitted to stdout. Redirecting it to a file is an explicit operator action; the utility itself does not write. Process collection records only PID and executable name, never command-line arguments or usernames. Paths and environment values are not included.

Unknown measurements are null or explicitly unavailable. Missing data is not a compatibility failure or a compatibility pass.

## Local API discovery

Only when the operator has an existing local Studio instance and explicitly supplies its loopback URL, the pinned source confirms a cheap liveness route and an OpenAPI route. Use the liveness utility:

    python tools/unsloth/host_qualification/probe_liveness.py --url http://127.0.0.1:8000/api/liveness

Use the schema capture utility:

    python tools/unsloth/host_qualification/capture_openapi.py --url http://127.0.0.1:8000/openapi.json

Both tools make one GET to an exact allowlisted path, permit only localhost or loopback IP literals, disable proxy use, reject redirects, send no credentials, and write nothing. Liveness responses are capped at 64 KiB; OpenAPI responses are capped at 8 MiB and hashed with SHA-256. They do not scan ports, retry alternate addresses, call MCP, or invoke application operations.

The /api/health endpoint exists in pinned source, but its default path may initiate background hardware detection; it is not called by these read-only probes. Do not place API keys on command lines.

No local Studio URL has been provided. No request has been made.
