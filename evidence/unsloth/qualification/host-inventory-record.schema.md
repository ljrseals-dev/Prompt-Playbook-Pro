# Host inventory evidence record schema

Required fields:

- record_id and timestamp_utc
- collection_tool_revision and source_revision
- operating_system, os_version, architecture
- cpu_model, cpu_instruction_support
- system_ram_bytes
- gpu_vendor, gpu_model, vram_bytes, driver_versions
- disk_capacity_bytes and disk_available_bytes
- python_version and installed_runtime_versions
- relevant_processes (PID and executable name only)
- collection_status and per-field unavailable reasons
- redaction_summary and limitations

No username, environment variable, credential, command-line argument, private path, or file contents may be retained. Unknown values must be null or explicitly unavailable. A host inventory is not a compatibility verdict.
