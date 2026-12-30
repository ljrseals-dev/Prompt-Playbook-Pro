# STACKALIGN-SECURITY-ARCHITECTURE

**Work order:** `STACKALIGN-P0-SECURITY-001`  
**Objective:** document and enforce explicit security boundaries without granting new authority.

Threat-model CLI-to-privileged-helper flow, command allowlists, environment sanitization, argv boundaries, output redaction, filesystem traversal, symlinks, TOCTOU, secrets, dependency provenance, SELinux, systemd isolation, resource limits, service identities, sockets and network exposure.

Require fixed command paths where privileged execution needs them; strict argument validation; no shell interpolation; minimal environment; bounded output; safe temporary paths; no-follow file handling; explicit ownership/mode; secret-safe logs; pinned and verified dependencies; least-privilege service units and SELinux policy. Do not silently disable SELinux or systemd hardening to make a test pass.

Keep administrator-managed multi-site hosting separate from independent-user shared hosting. Separate document roots do not prove tenant isolation. Independent tenants require distinct Unix identities, PHP-FPM pools/sockets, filesystem boundaries, process/resource limits, credential isolation and adversarial cross-tenant tests. Until demonstrated, tenant provisioning and shared hosting remain blocked.

Required evidence: threat model, trust-boundary diagram, source-to-test traceability, adversarial test results, exact CI, dependency provenance and independent review. Do not claim tenant isolation, privilege safety or supply-chain integrity from static inspection alone.
