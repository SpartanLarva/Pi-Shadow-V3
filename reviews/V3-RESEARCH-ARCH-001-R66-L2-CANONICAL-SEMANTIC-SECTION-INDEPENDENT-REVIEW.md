# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION — Independent review

**Date:** 2027-01-01  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch reviewed:** `task/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION`  
**Base:** `d6b0e4e58e056ed036906eecc3869bd9a96697e6` (parent `f86e4404f6510273243a8293bbda4f035b45f027)  
**Reviewed tip:** `7ff1d934442b0ada9baefa06a33cf2844a732ed3`  
**Substantive commit:** `761a0209ae5c01a707d69c663f4187407aee5a50`  
**Report commit:** `7ff1d934442b0ada9baefa06a33cf2844a732ed3`  
**Proposal blob:** `03582434e229e1edf77597c8af745366ad833d41`

## Verdict

**FAIL — CORRECTION REQUIRED.**

The proposal makes useful progress: JCS over a deliberately restricted JSON value is a plausible minimal candidate; the semantic/non-semantic digest boundary is explicit; validator semantic identity remains inside while build/release identity remains outside; and the example digest is reproducible. The official RFC references checked by this reviewer support the core descriptions of JCS, I-JSON and deterministic CBOR.

However, the proposed semantic-section boundary conflicts with the R66-R3 consolidation's explicit placement of kind id and logical contract version in the kind-contract row key. The time rule also conflicts with R18's required scope identity, and the document contains a false statement about distinct input texts mapping to the same digest. The numeric rejection rule is not yet specified at the parsing boundary needed to reject `-0` reliably. These are substantive defects in the proposed contract, not cosmetic review notes. No Owner decision should be made from this version.

## Review scope and evidence

1. **Branch and commit sequence — PASS.** GitHub confirms the task branch at `7ff1d934...`; the substantive commit `761a0209...` has parent `d6b0e4e...`, and the report commit `7ff1d934...` has parent `761a0209...`. The stated base is the task issuance commit's parent, `f86e4404...`.
2. **Changed-file scope — PASS.** Compare from `d6b0e4e...` to `7ff1d934...` reports 2 commits ahead, 0 behind, and exactly four changed paths: new proposal, new Channel B report, appended CURRENT_STATE §20EU, and the single row-139 status update in NEXT_ACTIONS.md. The substantive commit changes only the proposal and those two state/action files; the separate report commit adds only the report.
3. **Protected refs — PASS.** Current GitHub branch heads remain `main = 3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281` and `development/v3-build = 53e63f9bfcfd5bea0061885a1238e953abba37ad`. Neither is the task branch or reviewed tip.
4. **Owner-decision fidelity — PASS WITH BLOCKING CONFLICT.** The proposal preserves DL-079 S-2(i)–(iii), DL-080 S-3 and DL-083 S-6 as accepted inputs, keeps D-1…D-4 open, does not create a decision-log entry, and grants no implementation authority. However, B-2 and the worked example include `artifact_kind_id` and `contract_version` inside the hashed `semantic` object. R66-R3 consolidation §4.1 explicitly places those values in the kind-contract row key `(artifact_kind_id, contract_version)`; its separate semantic-section row is the conformance definition plus validator contract id and semantic version. This is a material mismatch with the governing source classification. See IR-01.
5. **Semantic/build separation — PASS.** Validator contract id and semantic version are included; build, package, release and repository commit are excluded from semantic identity and remain in the adapter release manifest, consistent with DL-079 and R66-R3 §4.1–§4.2.
6. **R18 identity coverage — FAIL.** R18 §3 requires scope identity to include applicable timezone/calendar/session convention. Proposal §4.9 says local time and time zones are not allowed in the semantic section. The proposal may reasonably reject ambiguous local timestamps, but it cannot prohibit the semantic timezone/calendar/session identity required by R18. See IR-02.
7. **Canonicalization and failure handling — FAIL.** The core JCS description is accurate, but §5's statement that “two different texts never fail silently into the same digest” contradicts §6.3 and the purpose of canonicalization: whitespace, object-member order, equivalent JSON string escapes, and changes confined to `non_semantic` are intentionally allowed to yield the same digest. Also, `-0` is a valid JSON number token which JCS serializes as `0`; rejecting it requires lexical validation before a parser collapses it to numeric zero. The report admits the scratch script did not test this and proposal §5 does not define the necessary token-preserving parse step. See IR-03 and IR-04.
8. **Standards — PASS WITH EVIDENCE LIMITATION RESOLVED BY REVIEW.** The RFC Editor plain-text versions were independently checked: RFC 8785 §§1, 3.1, 3.2.1–3.2.4; RFC 7493 §§2.1–2.3; RFC 8949 §§4.2.1–4.2.3 and 5.5–5.6. The status descriptions are correct: RFC 8785 is Informational, RFC 7493 is Standards Track, and RFC 8949 is an Internet Standard (STD 94). JCS preserves Unicode string data “as is”; the NFC-or-reject rule is therefore a Pi Shadow proposal layered on top of JCS, not behavior supplied by JCS. The RFC sources were inspected online; no source files were downloaded and no source-file hashes are claimed.
9. **Worked digest — PASS.** Independently computed from the exact published UTF-8 string: 341 bytes; SHA-256 `ded49e29df11005ad8a5ea669ae812d72c32d359879a5e44b07bc3ba998e346c`. The three reported semantic-difference digests were also independently reproduced: DF-1 `44102ff51878f542f4191c4427346a879311edb6afd9bde8b82d99880e7e0912`; DF-2 `a23dbb2c44ebdfe46dce8d1f5fb8504cd9a6314156620272f8455c6d1388b08f`; DF-3 `eafae118f4c7f8dc5415825eb2363e2a3ff72120bfb083d793eccfb5c9d80071`. This verifies the listed calculations, not a complete canonicalizer.
10. **Earlier sources — PASS WITH REPORT DEVIATION.** This reviewer read the relevant R66-R2 §§4.1–4.5, 5.3–5.4 and 8; CONTRACT-6 §§4, 7.2–7.3 and 17; R66-R3 §§4.1–4.4; R18 §§3–5; and DL-079/DL-080/DL-083. Claude's report explicitly says R66-R2 and most of CONTRACT-6 were not re-read in full during implementation. The review therefore checked the cited governing clauses directly rather than accepting the summary. CONTRACT-6 remains unchanged; F2-R-11d is accurately flagged but not edited.
11. **Local pre-commit evidence — PASS WITH LIMITATION.** The report and Owner message describe full staged-diff reads, `cmp`, hook, privacy scan and `git diff --cached --check` for both commits. Those local commands and the hook cannot be independently re-run from GitHub in this review. They remain implementer-reported, not independently verified.
12. **Out-of-scope activity — PASS WITH LIMITATION.** GitHub changes are documentation-only. The report states that SQL/DDL, PostgreSQL, tests, Lab, runtime, host and data access were not used. No such environment was accessed in this review.

## Blocking findings

### IR-01 — Semantic section duplicates fields assigned to the kind-contract key

**Evidence:** Proposal §3 B-2 says kind id and logical contract version are inside `semantic`; §6.1 includes `artifact_kind_id` and `contract_version` in the hashed example. R66-R3 consolidation §4.1 instead places artifact kind id and logical payload/schema contract version in the kind-contract row key `(artifact_kind_id, contract_version)`, while the semantic section contains the conformance definition and validator contract id/semantic version.

**Required correction:** Align the boundary with R66-R3 §4.1. Do not silently duplicate the row-key identity fields inside the hashed semantic section. Remove them from the semantic example and define the L2 envelope/row binding so the definition digest is associated with the correct immutable kind-contract row. If a deliberate duplicate is considered necessary, it would be a change to the accepted source classification and must be presented to the Owner as a separate explicit choice, not assumed in this proposal.

### IR-02 — Time rule excludes required R18 scope identity

**Evidence:** R18 §3's Scope dimension includes exact boundaries and inclusivity plus timezone/calendar/session convention. Proposal §4.9 prohibits time zones in the semantic section.

**Required correction:** Distinguish ambiguous local timestamps from explicit timezone/calendar/session identifiers. Preserve a deterministic representation for every applicable R18 scope identity dimension (for example a declared UTC instant representation plus an explicit canonical timezone/calendar/session identifier where semantically required). Do not weaken R18 by omitting those dimensions. The exact member names and value grammar may remain for D-3, but the canonicalization contract must permit them.

### IR-03 — False claim about distinct texts and digest equivalence

**Evidence:** Proposal §5 says “two different texts never fail silently into the same digest.” Proposal §6.3 intentionally shows different texts (member order, whitespace, escaped versus literal `é`, and different `non_semantic` content) producing the same digest.

**Required correction:** State the intended equivalence relation precisely: different JSON texts that parse to the same accepted semantic value canonicalize to identical bytes; changes confined to `non_semantic` do not affect the digest; a semantic-value change that changes the canonical semantic value changes the canonical bytes (with SHA-256 collision resistance assumed). Invalid or ambiguous input is rejected. Do not claim distinct texts always have distinct digests.

### IR-04 — Rejection of `-0` lacks a defined lexical-validation boundary

**Evidence:** Proposal §4.5 N-1 rejects `-0`; §5 repeats that rejection. Proposal §6.5/report acknowledge the scratch script parsed `-0` as integer zero and did not test the rejection. JCS itself serializes negative zero as `0` (RFC 8785 Appendix B).

**Required correction:** Define how the input parser preserves and validates the original JSON number token before numeric conversion. The rule must reject the lexical token `-0` and all fraction/exponent forms before any lossy parser conversion, while retaining the stated safe integer domain. Alternatively, remove the special lexical rejection of `-0` and explicitly accept JCS's `-0` → `0` equivalence, but that is a change to D-2 and must remain Owner-reserved. Do not claim the current text already guarantees this behavior.

## Non-blocking clarifications

- **IR-05 — Example identifier grammar.** V-1 calls `validator.contract_id` a “K-1-style identifier”, but the example value `example.validator-contract` contains a dot and hyphen, neither allowed by K-1's `[a-z][a-z0-9_]{0,63}`. Either define a separate value grammar or make the example conform.
- **IR-06 — Non-semantic envelope validation.** Clarify that §4.1's restricted value types and semantic-model required/unknown-member rules apply to `semantic`; state separately which generic parse/I-JSON/duplicate-key constraints apply to `non_semantic`. As written, §5's “value type outside §4.1” could be read as restricting both sections, while B-1 describes `non_semantic` more broadly.
- **IR-07 — NFC reference.** RFC 8785's no-normalization rule is correctly described. Before final acceptance, cite the exact Unicode UAX #15 revision/section used for the NFC validity test, or otherwise specify the Unicode normalization reference unambiguously.

## Scope of this verdict and unchanged statuses

This verdict rejects only the current R66-L2 proposal for correction. It does not reject JCS as a candidate, accept deterministic CBOR, or make any Owner decision. D-1/D-2 remain OWNER DECISION REQUIRED; D-3 remains OPEN; D-4 remains OWNER-RESERVED. Item 139 remains open. No decision-log entry is created.

The following remain unchanged: C1 FAIL — CORRECTION REQUIRED; C1-R1 accepted only within its bounded PASS WITH LIMITATIONS scope; C1-R1-C2 FAIL — CORRECTION REQUIRED and NOT ACCEPTED; R66-R3 PARTIAL — NOT ACCEPTED; R66-R2 PROPOSED outside DL-078…DL-083; O-2 BLOCKED; CONTRACT-6 PROPOSED. The proposal's F2-R-11d observation remains a flag only.

No recursive review-record task is requested. The next useful action is one bounded correction of IR-01…IR-04 and the non-blocking clarifications, followed by review of the corrected proposal. No implementation, SQL/DDL, tests, database, Lab, runtime, host, data, infrastructure or Production activity is authorized.
