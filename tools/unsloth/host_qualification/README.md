# Read-only host qualification

Standard-library-only host inventory for Windows, Linux and macOS. It reports available OS, CPU, memory, GPU, driver, disk, Python/runtime and process metadata. It never installs packages, changes environment variables, launches model workloads, writes files, elevates privileges, scans ports, contacts remote hosts, or uploads reports.

Run from the repository root:

    python tools/unsloth/host_qualification/inventory.py

The report is emitted to stdout. Redirecting it to a file is an explicit operator action; the utility itself does not write. Process collection records only PID and executable name, never command-line arguments or usernames. Paths and environment values are not included.

Unknown measurements are null or explicitly unavailable. Missing data is not a compatibility failure or a compatibility pass.

## OpenAPI capture

Only when the operator has an existing local Studio instance and explicitly supplies its loopback URL:

    python tools/unsloth/host_qualification/capture_openapi.py --url http://127.0.0.1:8000/openapi.json

The capture utility permits only localhost or loopback IP addresses, rejects redirects, makes one GET request, sends no credentials, and prints status, content type, SHA-256 and the schema. It does not scan ports, retry alternate addresses, call MCP, or invoke application operations. If the server requires authentication, do not put API keys on the command line.

No local Studio URL has been provided. No request has been made.
