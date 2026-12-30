# STACKALIGN-TLS-LIFECYCLE

**Work order:** `STACKALIGN-P1-TLS-001`  
**Objective:** define safe, independently gated certificate issuance, activation and renewal.  
**Dependency:** accepted P0 config/security and the relevant hosting validation gate.

Define certificate lineage and ownership; ACME client selection; HTTP-01 and DNS-01 flows; challenge routing; credential transport; DNS API secret handling; staging; atomic activation; renewal scheduling; failure detection; service reload validation; expiry alerts and recovery.

Treat issuance, renewal, migration and revocation as separate capabilities with separate gates. Keep each blocked until its own acceptance passes. Default to ACME staging during development. Never transmit DNS credentials in command-line arguments or logs. Restrict credential files and service identities. Do not disable TLS verification or fall back to insecure protocols.

Test expired/near-expiry certificates, invalid chain, hostname mismatch, challenge failure, DNS propagation delay, API outage, rate limit, wrong account, compromised/absent credential, interrupted issuance, partial chain, failed activation, failed reload, renewal timer failure and rollback.

No live issuance, renewal, DNS mutation or certificate replacement without explicit operator authorization. Report exact client/version, lineage, challenge method, evidence, CI run, and unresolved external prerequisites.
