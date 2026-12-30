# OpenAPI capture record schema

A capture record must contain:

- capture_id: unique non-secret identifier
- timestamp_utc: ISO-8601 UTC timestamp with Z suffix
- operator_approval_reference: reference to explicit local-instance configuration/approval; never credentials
- base_url: loopback URL only; redact path/query values if they could contain secrets
- request_method: GET
- request_path: exact OpenAPI path
- response_status: actual HTTP status
- content_type: actual response Content-Type
- schema_sha256: 64 hexadecimal characters computed over exact response bytes
- server_version: value from OpenAPI info.version, or null
- source_revision: immutable pinned source SHA, or explicit unavailable status
- artifact_location: operator-controlled evidence path
- result: VERIFIED, SCHEMA-VERIFIED, NOT RUN, or unavailable status
- limitations: authentication, truncation, redirect, proxy, or version discrepancies

Never store API keys, cookies, authorization headers, personal media, or full private URLs. The capture utility does not persist files; the operator chooses the approved evidence destination.
