# Provider-side integration contract

Every target has an independent adapter boundary. The Unsloth provider adapter must not import, patch, write to, or directly modify Filmtool, Lux, 5-Senses Hearings, or Cryptnode. Each target repository remains a read-only integration candidate.

The provider adapter exposes versioned capabilities, schema-derived request/response types, explicit authentication configuration, bounded timeouts, cancellation only where verified, and typed unavailable/disabled/unsupported failures.

There is no implicit authentication inheritance between provider keys, target credentials, user sessions, MCP connections, projects, or processes. There is no privilege inheritance from a target application or a connected tool. Permissions are least-privilege and evaluated for each operation.

Offline behavior must be explicit: report cached capability data and its age, refuse operations that require unavailable services, and never silently fall back to a remote endpoint. Failure behavior must be explicit and side-effect-free. Fixtures and mocked responses are used for provider compatibility tests; live target integration requires separate approval.
