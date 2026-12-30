# Security acceptance case catalogue

This directory contains offline checks of the required negative-test catalogue. It does not execute security probes or send requests to a Studio instance.

Live tests require an explicitly authorized isolated test environment, a disposable account, synthetic fixtures, and an approved test plan. A denied operation must have no side effects. There is no privilege inheritance between API keys, sessions, projects, or MCP tools. Tests must not use network access or filesystem access beyond the isolated fixture root. No test may broaden permissions. Any execution requiring additional authorization is BLOCKED — USER APPROVAL REQUIRED.
