# PHASE 1C-0 / E2-D04 — UNIT-NAME IDENTITY DISCOVERY — OWNER DECISION RECORD — 2026-12-15 (R10.17 SUCCESSOR)

Status: OWNER-ACCEPTED DECISION RECORD (naming policy only) / NOT AUTHORIZED FOR IMPLEMENTATION
Date of decision: 2026-12-15 (owner timezone Europe/Sofia).
Recorded by: Claude (technical executor and challenger), documentary record only.
Provenance: the owner explicitly accepted Alternative 1 + Reading X in a direct owner chat message on 2026-12-15. No message identifier, timestamp or external evidence reference is recorded or invented here.
Successor note: this file is the R10.17 versioned successor of `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15.md` (SHA-256 `3e5f093b397b21de100a484743a1aea209ea961d7cad7c455794fb73d2cf5ebe`, preserved unchanged). Changes: the provenance statement above (replacing the earlier provenance wording), the pointer in §8 to the feasibility brief successor, and this note. The decision text and all scope limitations are unchanged.

## 1. Decision

The Owner explicitly accepted, on 2026-12-15:
- **Alternative 1 — Reversible / Embedded Mapping**; and
- **Reading X — Existing Host-Managed Representation**.

Classification: OWNER-ACCEPTED (an owner decision explicitly accepted and recorded in a source document; per Mapping Draft 0.4 §3.1 this does not elevate the status of any other document). It is not a recommendation or proposal. No HD identifier and no new policy identifier is assigned; no existing accepted convention requires one.

## 2. Decision basis

- `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_DRAFT_03.md` — SHA-256 `fec9fe8d767002bbfc4a7e6f4edc5f411d846f26af4d462aa91ea25541767a3b`. This is the reviewed decision basis. Draft 0.3 remains a historical draft: its own status line ("DRAFT 0.3 / OWNER DECISION REQUIRED / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION") is not rewritten, and Draft 0.3 is preserved byte-for-byte.
- `PHASE_1C_0_E2_D04_EXISTING_DISCOVERY_RECONCILIATION_AUDIT_DRAFT_02.md` — SHA-256 `d76cbe2f934cf820c7acbc3d78969ca7a6abc140ccf215aa978a54914e88ac93`. Evidence source and four-capability distinction (identity discovery, lifecycle-state recovery, proof of release, safe reuse).
- Accepted Launch Attempt Identity Option A (Master R10.15 §40).
- Accepted `HD-E2-D04-UNIT-SCOPE-05` Option B.

## 3. Accepted rule

A future systemd unit-name mapping must be deterministic and reversible: an enumerated, already-materialized unit name must identify or recover its originating `launch_id`.

The unit name is an existing host-managed representation of the identifier. It is not a new Pi Shadow identity abstraction, Source of Truth, registry, journal or independent persistence mechanism.

This is not a guarantee of recovery or durability.

## 4. Exact boundaries

- Accepted Launch Attempt Identity Option A is unchanged (`launch_attempt_ref = launch_id`).
- Accepted `HD-E2-D04-UNIT-SCOPE-05` Option B is unchanged.
- `launch_id` remains a correlation identifier with no independent durability.
- If `launch_id` is lost before the unit name is materialized, this decision provides no recovery.
- Systemd manager state carries the name only while the unit is loaded.
- The journal may carry the name only if corresponding records were created and retained; retention and completeness remain NOT VERIFIED.
- No guaranteed journal recovery path and no durable pre-append anchor is created.
- No new persistence structure, registry, manifest, metadata store or identity abstraction is authorized.
- No lifecycle-state recovery, attestation proof, E2 completion proof, Ledger append proof, release proof or safe-reuse proof is implied.
- Windows 2, 3 and 4 remain NOT PROVEN reconcilable / NOT PROVEN unreconcilable.
- G-D remains OPEN / NOT PROVEN. G-E and G-F are unchanged.
- The unit mechanism (static / template / transient) remains OPEN.
- Implementation remains NOT AUTHORIZED. Production remains NOT APPROVED / NOT AUTHORIZED.

## 5. Naming policy versus implementation authorization

This record accepts a naming policy (what a future mapping must satisfy). It does not authorize writing, specifying in code, testing or deploying a unit-name generator, a unit file, a template or any transient unit, and it does not select an encoding. No concrete encoding, character mapping, prefix or unit mechanism is chosen here. Any such choice requires its own specification and owner decision.

## 6. Not decided and not changed

Persistence, lifecycle, lease, release and reuse mechanisms; the unit mechanism; the concrete encoding; collision handling; namespace and parsing rules; windows 2–4; G-D, G-E, G-F; all other gates and statuses (G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED).

## 7. Source limitations and unresolved facts

- The reversibility rule is not specified: the encoding, unit-name constraints (permitted characters, length) against the `launch_id` pattern, injectivity, collision handling, namespace separation and malformed/foreign-name rejection are NOT VERIFIED and unspecified.
- Journal retention and completeness: NOT VERIFIED.
- No Lab/runtime verification is claimed in this record.
- Dependent local candidate documents (Contract Draft 2.4, Minimum Capability Map Draft 0.3, Human Decision Sheet Draft 0.44, Register Draft 0.60) are not updated and may carry pre-decision language.

## 8. Next proposed task (proposal only)

`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md` — a bounded documentary brief for a Reversible Unit-Name Mapping Contract feasibility and constraints task. It is a proposal for a bounded specification task and is not implementation authorization.