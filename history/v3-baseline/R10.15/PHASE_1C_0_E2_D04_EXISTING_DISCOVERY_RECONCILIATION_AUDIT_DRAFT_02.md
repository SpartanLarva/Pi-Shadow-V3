# PHASE 1C-0 / E2-D04 — EXISTING DISCOVERY / RECONCILIATION AUDIT — DRAFT 0.2

Status: DRAFT 0.2 / READ-ONLY AUDIT / NOT APPROVED. Documentary evidence only.
Draft 0.2 is a narrowly scoped documentary correction of Draft 0.1 (Draft 0.1 is preserved unchanged, SHA-256 `b9ab1897cee9f8ce54269f8382ec52a815a39becf6acd8ba3bc22df43d173d1d`). It adds no new verification and no new runtime observation; all evidence is that of Draft 0.1. It is submitted for ChatGPT review first; Master and Current State are not updated by it.
Date: 2026-12-15 (Lab clock UTC; owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Independence: I authored the Launch Attempt Identity Semantics Decision Note Draft 0.1 and the Boundary Audit; this audit reviews evidence, not my own conclusions, but the author overlap is disclosed. Internal review is not an external audit.

## 1. Executive conclusion

1. No existing source in the inspected scope discovers an outstanding activation by itself. There is no Coordinator, no restart/reconciliation consumer, no UID-pool/lease producer, and no E2 observer producer or persistence in V3 or V2 (MISSING; Section 6).
2. systemd (259.5, local man pages + two read-only observations) retains runtime state of a loaded unit, including `InvocationID`, until the unit is garbage-collected. Runtime state is lost on unload and on host restart. The persistent journal (`/var/log/journal`, directly observed) retains `_SYSTEMD_INVOCATION_ID`-tagged records after unload and after reboot. These are EXISTING capabilities of the host, not Pi Shadow capabilities. No Pi Shadow code calls them for this purpose.
3. What is recoverable after a Coordinator restart is a unit name and an InvocationID — only if the unit name is known or enumerable. `launch_id` (the accepted correlation identifier) is NOT recoverable from systemd or journal unless the unit-name/mapping generator embeds it. That generator and the unit mechanism are OPEN (Map 0.3 §2.2 lines 86–88; UNIT-SCOPE-05 Option B).
4. No window (2, 3 or 4) is proven unreconcilable. No window is proven reconcilable either. The accepted condition for opening the durable pre-append anchor question (a specific window demonstrated unreconcilable through already available and accepted sources) is NOT met by this audit.
5. Process absence, timeout, lease expiry or failed state is not proof of unit release. Proof of unload is not obtainable from a stored result: man `systemd.unit(5)` states execution results are lost on unload "except for what is stored in the log subsystem". Release of an activation is therefore not provable from any existing Pi Shadow evidence source (NOT VERIFIED whether journal records the unload event itself).
6. (Draft 0.2) Four capabilities are separate and are not interchangeable: identity discovery, lifecycle-state recovery, proof of release, safe reuse (§9A). A deterministic `launch_id → unit name → InvocationID` mapping could at most be a prerequisite for identity discovery; it is not, by itself, proof of attestation success, E2 gate completion, Ledger append initiation or completion, unload/release, safe reuse, or durable recovery across host restart. It is not claimed to be sufficient for reconciliation.

## 2. Scope, method, boundaries

READ-ONLY. Commands used: `man -P cat` on systemd.unit(5), org.freedesktop.systemd1(5), systemd-run(1), systemctl(1); `systemctl show` and `systemctl list-units --all` on already-loaded units; `journalctl --disk-usage/--list-boots/-u/_SYSTEMD_INVOCATION_ID=` read-only; `ls`/`grep`/`find`/`git status` on V3 and V2. NOT invoked: `GetUnitByPIDFD`, `GetUnitByInvocationID`, `/proc` inspection, DB access, Ledger construction/append/recovery, any systemctl state-changing verb, any test. No `systemctl show` on a non-existent unit (it may load one). Exact grep patterns are in Section 11.

## 3. Strict distinctions applied

correlation identifier ≠ durable recovery anchor; imported ≠ called; called ≠ data producer; source capability ≠ runtime-active; process absence ≠ systemd unit release; accepted authority scope ≠ implemented capability.

## 4. The three windows

### 4.1 Window 2 — after systemd unit activation, before attestation

- What exists at the moment of loss: a loaded unit (active or activating) in the systemd manager with an `InvocationID`; processes in its cgroup. No Ledger record, no `.uncertain` marker (marker is written only at append, `ledger_store.py`; see Data Contract Trace Draft 0.1). `launch_id` exists only in Coordinator memory (Map 0.3 line 125: in-memory Coordinator state is not durable evidence).
- Discovery after Coordinator restart: possible in principle only by enumerating the live manager (`ListUnits`, man line 632; units must be loaded) filtered by a unit-name rule. `GetUnit(name)` fails if the unit is not loaded (man line 545). `LoadUnit` would load from disk (man line 553) and is a state-affecting call; not used. The unit-name rule is OPEN, so the filter is undefined. EXISTING host capability; no Pi Shadow consumer.
- Identity recoverable: unit name; `InvocationID` (property, man line 1183; directly observed on `pishadow-v3-exchangeinfo.service`). `launch_id`: not recoverable unless embedded (NOT ESTABLISHED).
- Lifecycle state recoverable while loaded: ActiveState/SubState/Result (observed fields). After unload: none from the manager.
- Host restart: transient unit definitions (`/run/systemd/transient`, `/run` is tmpfs — observed) vanish; processes die; manager state is empty. Static/template unit files under `/etc/systemd/system` survive but their previous invocation state does not. Journal survives (persistent journal directory exists, 2 boots listed — observed).
- Verdict: NOT PROVEN unreconcilable; NOT PROVEN reconcilable (name rule and mapping OPEN).

### 4.2 Window 3 — after attestation, before E2 gate completion

- Additional fact at loss: the attestation (PIDFD → `GetUnitByPIDFD()` returns unit id and invocation id together, man lines 549–551; since systemd 253, man line 4856) lives only in Coordinator memory. No persisted attestation record exists (no producer; Section 6).
- E2 gate state: no E2 producer or persisted result exists in inspected code; whether the E2 read-only gate is safely repeatable is a contract property of the proposed design, not a verified implementation (NOT VERIFIED).
- Discovery/identity/host-restart: as Window 2. Re-attestation after restart requires a live PID in the unit; PIDFD is process-bound and does not survive the Coordinator process. Not an existing evidence source after restart.
- Verdict: NOT PROVEN unreconcilable; NOT PROVEN reconcilable.

### 4.3 Window 4 — after E2 completion, before Ledger append

- Additional fact at loss: E2 completion result exists only in memory (no persistence in inspected code). No durable record of the E2 outcome; the Ledger record has no E2 or UID-lease reference (`LAUNCH_KEYS` = type,id,launch_id,invocation_id,unit,lease_expires_utc; Data Contract Trace Draft 0.1).
- The `<path>.uncertain` marker does not cover this window: it is written only once an append begins (Window 5 starts there). `recover_uncertain` cannot help before that point.
- Discovery/identity: as Windows 2–3. Whether the gate must be re-run (E2 completion is not evidence-bearing after restart) is a design question, not an existing mechanism.
- Verdict: NOT PROVEN unreconcilable; NOT PROVEN reconcilable.

## 5. Evidence available after Coordinator restart

| # | Source | Survives Coordinator restart | Survives host restart | Gives unit name | Gives InvocationID | Gives launch_id | Gives lifecycle state | Class |
|---|---|---|---|---|---|---|---|---|
| 1 | systemd manager live state (ListUnits/GetUnit; systemctl show on loaded unit) | yes, while unit loaded | no | only via enumeration rule (OPEN) | yes (observed property) | no | yes while loaded | EXISTS (host capability); no Pi Shadow consumer |
| 2 | systemd unit unload/GC | n/a | n/a | n/a | results lost on unload (man) | n/a | none after unload | EXISTS (documented semantics) |
| 3 | Persistent journal (`_SYSTEMD_UNIT`, `_SYSTEMD_INVOCATION_ID`, manager message "Deactivated successfully" with INVOCATION_ID) | yes | yes (persistent dir; retention/vacuum NOT VERIFIED) | yes | yes | no | partial (events); unload event NOT VERIFIED | EXISTS (host capability, observed on exchangeinfo); no consumer |
| 4 | Access Ledger durable records (`ledger_v3.py`, `ledger_store.py`) | yes | yes (fsynced file) | only after append | only after append | only after append | only post-append | PARTIALLY IMPLEMENTED (untracked research code; not deployed) |
| 5 | `<path>.uncertain` marker + `recover_uncertain` | yes | yes | n/a | n/a | embedded line only | LANDED/ABSENT, Window 5 only | PARTIALLY IMPLEMENTED |
| 6 | UID-pool / lease record | — | — | — | — | — | — | MISSING (no producer) |
| 7 | E2 attestation / gate result persistence | — | — | — | — | — | — | MISSING (no producer) |
| 8 | Coordinator in-memory state | no | no | — | — | — | — | not evidence (Map 0.3 line 125) |
| 9 | Coordinator / restart-reconciliation consumer | — | — | — | — | — | — | MISSING |

## 6. Lineage: producer → persistence → consumer

| Claimed evidence source | Producer | Persistence | Consumer | Verified how | Class |
|---|---|---|---|---|---|
| systemd runtime unit state/InvocationID | systemd manager (host) | manager memory; lost on unload and reboot | no Pi Shadow code | man pages; `systemctl show` on `pishadow-v3-exchangeinfo.service` | EXISTS / no consumer |
| Journal records with InvocationID | journald (host) | `/var/log/journal` | no Pi Shadow code for this purpose | `journalctl` read-only; exchangeinfo run at 2026-12-15 00:10:26 UTC found by InvocationID match | EXISTS / no consumer |
| Ledger launch/resume records | none in V3 (only test helper `launch_rec`, `test_ledger_v3.py:39-43`) | `ledger_store.py` file | none in V3 | Boundary Audit Draft 0.1 (no caller) | PARTIALLY IMPLEMENTED |
| UID lease | none found | none | none | grep patterns §11; Master R9.6 report (lines 2269–2276) says no producer | MISSING |
| `launch_attempt_ref` | none (alias of `launch_id` by decision; no code field) | none | none | grep; Data Contract Trace | MISSING (by design: no new field) |
| E2 observer result | none found | none | none | grep §11 | MISSING |
| Coordinator | none found | none | none | grep §11; no `pishadow-exp-*` or ledger/coordinator unit in `/etc/systemd/system`; only `pishadow-v3-exchangeinfo` service/timer for V3 | MISSING |

Note: `audits/a1_2_exec_reconcile_selection_exploratory.py` matches "reconcil" but is a trading-denominator reconciliation; unrelated (read first 12 lines).

## 7. Unit release / reuse

- Documented semantics (`systemd.unit(5)`, "UNIT GARBAGE COLLECTION"): a unit is retained while a job is pending, it is starting/running/stopping, it has running processes, it is referenced by IPC clients or other units, or it is failed (unless `CollectMode=inactive-or-failed`). After unload the manager has no record of results.
- Observed unit `pishadow-v3-exchangeinfo.service`: loaded, inactive/dead, `CollectMode=inactive` (default), still loaded with InvocationID retained although inactive (it is referenced by its timer). Shows that "inactive" does not imply "unloaded".
- `UnitNew/UnitRemoved` signals (man line 793) report load/unload, but they are signals: a restarted Coordinator that did not subscribe cannot replay them. Existing evidence of unload after the fact: NOT VERIFIED.
- Therefore: timeout, process absence, lease expiry, failed state, and "inactive" are each NOT equivalent to proven release. Proven release needs (a) a manager query showing the unit is not loaded, which is a negative answer indistinguishable from "never existed" for a name the Coordinator cannot prove it created, or (b) a journal event proving unload; (b) is NOT VERIFIED. Reuse of a unit name is a mechanism question (static/template/transient) that remains OPEN; the unit-name uniqueness is owned by the generator (OPEN).

## 8. Is any window proven unreconcilable?

No. Windows 2–4 depend on two OPEN items: unit mechanism (static/template/transient) and the name↔`launch_id` mapping. With a deterministic mapping and enumerable names, live manager state plus journal could plausibly identify an orphan; without it, they cannot map to `launch_id`. This is conditional, not demonstrated either way. The Owner-accepted condition for the durable pre-append anchor question therefore remains unmet: the anchor question stays OPEN / NOT PROVEN, no new anchor is justified by this audit.

## 9. Consequences for G-D, G-E, G-F

- G-D (no durable pre-append anchor): remains OPEN. Not triggered, not closed.
- G-E (no UID-pool producer/lease lifecycle): confirmed MISSING; no inference of lease durability, uniqueness or recovery semantics from accepted scope.
- G-F (no Coordinator/consumer for uncertain-launch outcomes): confirmed MISSING; the only restart-related consumer capability in code is `recover_uncertain`, scoped to Window 5.

## 9A. Four separate capabilities (added in Draft 0.2)

Definitions (no new semantics; Option A unchanged: `launch_attempt_ref = launch_id`, a correlation identifier with no independent durability; durable pre-append anchor `OPEN / NOT PROVEN`):

1. **Identity discovery** — mapping `launch_id` to a systemd unit name and, where available, to `InvocationID`.
2. **Lifecycle-state recovery** — recovering the unit's current or last known lifecycle state after Coordinator restart.
3. **Proof of release** — evidence that an activation has actually been unloaded/released, rather than merely inactive, failed, timed out, or without a running process.
4. **Safe reuse** — conclusive release of the previous activation, such that reuse cannot overlap or conflict with an unresolved activation.

A source that supports one capability is not thereby evidence for another. Draft 0.1 §§4–7 evidence is reused; nothing here is newly verified.

### 9A.1 Capability matrix

Legend: "could establish" = conditional on an OPEN item; "—" = nothing; NOT ESTABLISHED / NOT VERIFIED as in Draft 0.1.

| Capability | Deterministic unit-name derivation (not implemented; generator OPEN) | Existing manager state while the unit remains loaded | Persistent journal evidence | Unverified / unavailable | Survives Coordinator restart | Survives host restart |
|---|---|---|---|---|---|---|
| 1. Identity discovery | Could establish the forward map `launch_id → name` for a holder that still knows `launch_id`. Recovering `launch_id` from a name requires an invertible or embedded rule: NOT ESTABLISHED. Does not give InvocationID. | Name and `InvocationID` of a loaded unit (observed property on `pishadow-v3-exchangeinfo.service`), if the name is known or enumerable by a rule. `GetUnit` fails for a unit that is not loaded. | Name and `InvocationID` after the fact via `_SYSTEMD_UNIT` / `_SYSTEMD_INVOCATION_ID` (observed on the exchangeinfo run). Cannot map to `launch_id` without a naming rule. | Name rule; enumerability; name↔`launch_id` invertibility; unit mechanism (static/template/transient). | Name derivation: only if `launch_id` is still known, which Option A does not guarantee before the durable append. Manager state: yes while loaded. Journal: yes. | Name derivation: no (depends on a surviving `launch_id`). Manager state: no. Journal: yes for past invocations (retention NOT VERIFIED). |
| 2. Lifecycle-state recovery | — (a name carries no state) | ActiveState / SubState / Result while loaded. | Partial event history (e.g. the manager message "Deactivated successfully" with `INVOCATION_ID`, observed); completeness NOT VERIFIED. | Journal completeness and retention; any state after unload. | Manager state: yes while loaded. Journal: yes, partial. | Manager state: no. Journal: partial. |
| 3. Proof of release | — (a name does not show unload) | Only a negative answer ("not loaded"), indistinguishable from "never existed" for a name whose creation by this attempt is not proven. "Inactive" is not "unloaded" (observed: an inactive unit still loaded). | Unload event NOT VERIFIED. `UnitRemoved` signals are not replayable by a restarted Coordinator. | Existence of any durable unload record; signal subscription history. | NOT ESTABLISHED | NOT ESTABLISHED |
| 4. Safe reuse | Could give per-`launch_id` name uniqueness, which is the generator's responsibility. Gives no non-overlap proof against an unresolved activation. | A loaded unit signals a possible conflict while loaded; absence is not proof of release. | — | Everything that depends on capability 3; unit mechanism; reuse policy. | NOT ESTABLISHED | NOT ESTABLISHED |

### 9A.2 What the deterministic mapping is and is not

`launch_id → unit name → systemd InvocationID` is a potential prerequisite for identity discovery (capability 1) only. The first arrow would be a naming rule (not implemented; OPEN). The second arrow is a property read from systemd for a unit that is loaded, or recovered post hoc from the journal; it is not derived from the name.

It is NOT, by itself, proof of: attestation success; E2 gate completion; Ledger append initiation or completion; unit unload/release; safe activation reuse; durable recovery across host restart. It does not make any of windows 2, 3 or 4 reconcilable; it only decides whether an orphan found by enumeration could be tied back to a `launch_id`. Reconciliation of a window additionally needs lifecycle evidence, a release criterion and a reuse criterion, none of which exists in the inspected scope.

## 10. One minimal recommendation for the next owner decision (reworded in Draft 0.2)

The only item this audit identifies as a possible next owner decision is the unit-name generator rule, taken strictly as a **naming rule for identity discovery**: whether the unit name may be required to be derived deterministically from `launch_id`, and whether `launch_id` must be recoverable from that name. It introduces no new field, journal, registry, persistence structure or identity abstraction, and it does not change Option A.

Scope limits of that decision, stated so it is not over-read:

- Deterministic naming is not claimed to be sufficient for reconciliation (§9A.2). It is at most a prerequisite for capability 1.
- The generator decision is separate from, and must not be bundled with, any decision about persistence, lifecycle-state recovery, lease, release proof or safe reuse. Those remain OPEN; this audit does not recommend a mechanism for any of them and does not justify a new durable pre-append anchor.
- Whether the unit mechanism is static, template or transient is a different OPEN decision and is not implied by a naming rule.
- If the owner declines the naming rule, identity discovery for windows 2–4 stays NOT ESTABLISHED and the anchor question stays OPEN / NOT PROVEN.

This is a recommendation about what to decide next, not a decision and not an authorization.

## 11. Verification record

- Greps (V3 repo, excluding `.git`, `review_archives`, `__pycache__`, `results`; `*.py *.sh *.service *.timer *.conf *.json`): `coordinator|e2[_ -]?(observ|gate|evidence)|uid[_ -]?pool|reconcil|pending[_ -]?attempt|launch[_ -]?attempt|systemd1|GetUnit|ListUnits|dbus|sd_bus|pidfd` → one hit (unrelated). Markdown outside `review_archives` for `coordinator|uid pool|e2 observ` → no hit. File-name search (`*coord* *uid* *e2* *lease* *reconcil*`) → only the unrelated audit script. V2 repo: only a third-party `venv` false positive.
- Runtime observed: `/run` is tmpfs; `/run/systemd/transient` holds only `session-*.scope`; `/var/log/journal` and `/run/log/journal` exist; no `journald.conf.d` override; 2 boots in journal; 3.9G journal size; no `pishadow-exp-*` units; `pishadow-*` services loaded include collector, dashboard, discovery, feature-builder, liquidations-ws, observation, quotes-ws, shadow-collector, v3-exchangeinfo (list truncated at 12 lines; remaining unit files not enumerated here).
- Draft 0.2 adds no new verification; the items below are those of Draft 0.1.
- Not verified: journald retention/vacuum policy; whether journal logs unit unload; `GetUnitByPIDFD/GetUnitByInvocationID` behaviour (not invoked); E2 gate repeatability; unit mechanism; `systemd-run` collect semantics beyond man excerpts.
- Before/after repository state and scratch files: see delivery message.

## 12. Non-authorization statement

This audit authorizes no implementation, production deployment, UID-pool mechanism, unit mechanism, new persistence structure, Ledger access, E2 execution, DB access, or any previously unauthorized action. It changes no status: G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D-02.B/D-02.C/D-01/D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED / NOT INSTALLED. Documentary classification discrepancies are preserved, not resolved.

## 13. Draft 0.2 change record

| Section | Change | Why |
|---|---|---|
| Title / Status | 0.1 → 0.2; reference to preserved Draft 0.1 hash; review-first note | identify the revision and its lineage |
| §1 item 6 (new) | states the four-capability distinction and that deterministic naming is not sufficient | correct the boundary between identity discovery and lifecycle reconciliation |
| §9A (new) | definitions, capability matrix, scope of the deterministic mapping | the four capabilities were not separated in Draft 0.1 |
| §10 | reworded: naming rule limited to identity discovery; separated from persistence, lifecycle, lease, release and reuse decisions | Draft 0.1 wording could be read as implying that naming enables reconciliation |
| §11 | one line: no new verification | avoid implying a re-audit |
| §13 | this table | traceability |

Unchanged: §§2–9 and §12 content, all window verdicts (windows 2, 3, 4: NOT PROVEN reconcilable / NOT PROVEN unreconcilable), G-D `OPEN / NOT PROVEN`, G-E and G-F classifications (within the evidence scope of Draft 0.1), Option A, all gates and statuses, and the non-authorization statement in §12.