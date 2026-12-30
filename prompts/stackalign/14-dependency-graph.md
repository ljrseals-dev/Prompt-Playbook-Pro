# StackAlign prompt dependency graph

```mermaid
flowchart TD
  R[Repository reconnaissance] --> C[Master conductor and evidence ledger]
  C --> CFG[P0 configuration integrity]
  C --> BAK[P0 backup and recovery]
  C --> SEC[P0 security architecture]
  CFG --> F[Falsification harness]
  BAK --> F
  SEC --> F
  F --> I[Independent security review]
  I --> H[P1 hosting lifecycle]
  I --> T[P1 TLS lifecycle]
  I --> O[P1 operational evidence and checker]
  H --> O
  T --> O
  O --> PR[PR acceptance]
  PR --> REL[Release acceptance]
  REL --> P2[P2 performance and optional profiles]
```

P0 work streams may run in parallel only when their file scopes do not overlap and each has its own work order. Hosting/TLS remain blocked by relevant P0 gates. Release acceptance consumes all prior evidence. P2 must not start while critical P0/P1 gates are unverified.

## Evidence states

```text
DECLARED -> IMPLEMENTED -> TESTED -> CI_VERIFIED -> HOST_VERIFIED
                  |           |            |              |
                  +-----------+------------+--------------+--> INSUFFICIENT_EVIDENCE
Any state may be BLOCKED by a documented safety/dependency gate.
```

This diagram is a conceptual dependency map, not an automated status transition. The evidence checker is authoritative only for the records it validates; it does not prove the underlying capability is safe.
