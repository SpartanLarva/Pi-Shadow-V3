# Production Deployment-Topology Decision Brief Draft 0.3 — Dependency graph

Extract of Brief Draft 0.3 §7 (same text). Status: PROPOSED / NOT APPROVED.

```
 OWNER-ACCEPTED constraints (fixed inputs, not decided here):
   ORDER-04 order · UNIT-IDENTITY-03 · UNIT-SCOPE-05 Option B · Variant A · Option A (launch_id) ·
   Alt 1 + Reading X · OS-level sole-writer · same-writer recover_uncertain() · HD-E2-09 · ABORT-02
        |
        |                     [E1] Global non-reuse proof obligation  OPEN / NOT PROVEN
        |                     [E2] Mapping Draft 0.4 open items (prefix/suffix, encoding, parser/rejection,
        |                          enforcement point, unit mechanism)  OPEN
        |                     [E3] UID-pool pending-attempt anchor / producer (C2, C3)  NOT PROVEN
        |                     [E4] Lab systemd method invocation + authorization (GetUnitByPIDFD etc.)  OPEN
        |                                |
        v                                v
   D-02.A  Coordinator lifecycle     D-02.B  Worker-unit mechanism   (WAITS for E1-E4 + a concrete proposal)
   (READY; no upstream D-item)             |
        |                                  v
        |                            D-02.C  Pre-start execution + credential mapping   (WAITS)
        |                                  |
        +-----------------+----------------+
                          v
   D-01  Ledger path/config (principle READY; value WAITS) ---couples with---> D-03 Trusted writer principal (WAITS)
                          \                                   /
                           +---------------+-----------------+
                                           v
        Path-specific permissions review (Brief §6): requires D-01, D-02 (A, B, C) and D-03 each recorded as an
        accepted owner decision
```

| Edge | Type | Basis |
|---|---|---|
| D-02.A → D-03 | COUPLING (process relationship) | Whether coordinator and writer are one process or separate contexts under one principal depends on the coordinator model (Review 0.6 §3; Proposal 0.8 §3, §7) |
| D-02.B → D-02.C | DEPENDENCY (inference) | Where a pre-start context can exist depends on how the per-attempt unit is created and activated; not stated as a rule in any source |
| D-02.C → D-03 | COUPLING | A helper may mutate the Ledger only under the same trusted writer principal and never under the leased UID (Contract 2.4 §4.3; Proposal 0.8 §3) |
| D-01 ↔ D-03 | COUPLING (stated) | Ledger parent-directory mutation is part of the effective boundary; no candidate path may be accepted without evaluating its parent-directory chain (Contract 2.4 §4.2 and Draft 1.5 matrix; Proposal 0.8 §2.1, §6; Draft 0.2 §3) |
| E1–E4 → D-02.B | EVIDENCE GATE | Proof obligation, Mapping Draft 0.4 open items, UID-pool anchor and systemd invocation evidence are all still open |
| D-01, D-02.A/B/C, D-03 → permissions review | HARD GATE (stated) | Draft 0.2 §6, carried unchanged |
| D-02.A ↔ D-01 | NO DEPENDENCY established | No source makes either a precondition of the other |
