# PHASE 1C-0 / E2-D04 — MAPPING FEASIBILITY DRAFT 0.4 — STATUS RECORD — DRAFT 0.1

Status: DRAFT 0.1 / DOCUMENTARY STATUS RECORD / NOT AN AUTHORITY DOCUMENT
Date: 2026-12-16 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger).
Task: "PI SHADOW V3 — R10.22 Continuity Reconciliation & Next-Phase Readiness Assessment" (DOCUMENT-ONLY; received 2026-12-16 07:07).

## 1. Successor recorded

| Item | Value |
|---|---|
| File | `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_DRAFT_04.md` |
| SHA-256 | `9c556051cc66c253177724a7987832a4a2a2317e9d221ce2128d01241e6864c9` |
| Size and format | 40,363 bytes; 141 logical lines; 140 CRLF separators; no final newline; no bare LF |
| Document status line | `DOCUMENTARY FEASIBILITY SPECIFICATION / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION` (status remains; unchanged) |
| Original location | `/tmp/Project/DRAFT_04_STAGED/` on Lab; carried unchanged into the R10.23 package |
| Predecessor | Draft 0.3, SHA-256 `836f7bf741ee38e65c6b47039a80a7c792bc098881189f213f6624c7bace5dc8`; 38,732 bytes; 139 logical lines; 138 CRLF separators; no final newline. Immutable: the copy in `/tmp/Project/R10.22/` and the copy in `/tmp/Project/DRAFT_03_STAGED/` were both re-hashed in this task and are identical to that value. |

## 2. The two corrections (verified by the executor against Draft 0.3)

1. **§2 — Option B / Variant A.** The Option B wording is retained verbatim as historical source wording. Its final sentence ("Reuse is outside the accepted policy until systemd has released/unloaded the failed unit.") is stated to be superseded by the later owner-accepted Variant A decision and retained only as historical wording, not as the current reuse rule. Variant A is stated as the operative owner decision: reuse remains prohibited after release/unload, including failed pre-append helper-only activations; the other Option B boundaries are unchanged; Variant A / Option B compatibility at the enforcement/mechanism level is neither claimed compatible nor contradictory (`OPEN / NOT PROVEN`).
2. **§10 — non-authorization statement.** The phrase "does not itself decide reuse semantics after release" was replaced by wording stating that Draft 0.4 does not alter or extend the owner's Variant A decision, only records it, and introduces no mechanism or implementation authorization.

Executor verification: a line diff of Draft 0.3 against Draft 0.4 (after removing CR) shows differences only at Draft 0.3 lines 1, 3, 6, 24–25 and 139. Lines 1, 3 and 6 are version labels (title, status line, successor note: the note gained a Draft 0.4 paragraph and keeps the Draft 0.3 note as history). Lines 24–25 are the two §2 bullets (correction 1). Line 139 is the §10 non-authorization paragraph (correction 2). No other line differs. This is an executor check, not an independent review.

## 3. Status and limits

- Draft 0.4 is not approved, not reviewed by anyone but its author in this record, and authorizes nothing. It is not part of the R10.22 package or its manifest and is not Project-backed as far as the executor knows (`NOT VERIFIED`).
- It selects no encoding, prefix, suffix, unit mechanism or enforcement mechanism.
- The Global Non-Reuse Feasibility Audit is `CLOSED — NOT PROVEN` and was not repeated.
- Unchanged: global non-reuse proof obligation `OPEN / NOT PROVEN`; Variant A / Option B mechanism compatibility `OPEN / NOT PROVEN`; E2-D04, G0-VAL-E2, G0 `OPEN`; D6.6b `NOT APPROVED`; implementation `NOT AUTHORIZED`; production `NOT APPROVED / NOT AUTHORIZED`.
- Draft 0.4's own open items (its §9): prefix/suffix; concrete encoding; parser and rejection behavior; enforcement point; unit mechanism; installed-binary/runtime verification where required; the global non-reuse proof obligation.