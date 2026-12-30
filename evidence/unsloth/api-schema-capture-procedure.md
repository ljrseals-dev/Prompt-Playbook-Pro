# API and MCP Schema Capture Procedure

**Pinned source:** `unslothai/unsloth@286bf614d873407cbeff6c5cd54a4abe1c7eedd6`  
**Status:** WRITTEN — NOT COMPILED/RUN. Capture requires separate runtime approval.

## Preconditions

- Approved isolated host and exact pinned Studio build.
- Explicit permission to launch the local service and inspect its API.
- Loopback-only bind, authentication enabled where supported, no public/LAN exposure.
- No model downloads required for schema capture; do not load models.
- Record source commit, binary/package SHA-256, OS/architecture, runtime versions, launch arguments and effective listener address.
- Use a dedicated least-privilege test credential if authentication is required; never include it in evidence.

## OpenAPI capture

1. Start only the approved pinned service using its documented local launch path.
2. Retrieve `GET /openapi.json` from the loopback listener.
3. Preserve the raw response bytes without reformatting; calculate SHA-256 and byte length.
4. Record server identity, capture timestamp, HTTP status, content type and auth context.
5. Parse the schema offline and enumerate every path/method, operation ID, parameters, request body, response, error response, security requirement, media type and referenced schema.
6. Resolve all `$ref` references and validate that no reference is dangling.
7. Record streaming protocols, multipart field names, raw-body operations, upload limits and response framing.
8. Compare captured routes with the source route inventory; explain additions, omissions and conditional registrations.
9. Store schema under a path containing source commit and schema digest. Do not overwrite a prior capture.
10. Generate client types only from this captured schema. Review generated output; do not invent fields from examples or prose.

## MCP schema capture

MCP is disabled until the owner enables it in Studio settings. Do not enable MCP in production as part of this work order. In a separately approved disposable instance only:

1. Capture the effective owner-level MCP switch and per-tool Off/Ask/Allow settings.
2. Use a dedicated full-access test key only if required by the pinned gate; never use a production key.
3. Capture protocol version, server identity, `tools/list` result and every tool's complete JSON input schema.
4. Repeat discovery after disabling a harmless test tool and verify it disappears.
5. Attempt a direct call to that disabled tool and verify denial occurs before any sentinel side effect.
6. Record caller profile and key class; do not infer permissions from the displayed tool list alone.
7. Keep the production MCP state unchanged.

## Change control and acceptance

- Raw schema digest is the version identity; semantic diff is supplemental.
- Any required-field, auth, path, response or cancellation change blocks adapter release until reviewed.
- A schema capture is not proof of endpoint behavior.
- Live conformance tests require synthetic fixtures and separate approval.
- Current OpenAPI and MCP capture status: NOT RUN.
