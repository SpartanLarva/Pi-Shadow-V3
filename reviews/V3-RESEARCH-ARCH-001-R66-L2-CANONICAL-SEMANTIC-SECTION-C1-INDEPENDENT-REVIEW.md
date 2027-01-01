# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1 — Independent review

**Date:** 2027-01-01  
**Repository:** SpartanLarva/Pi-Shadow-V3  
**Task branch:** task/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1  
**Base:** f85ff72e60e6810a2a6e3c60fd945fac468880a4 (parent d40b945cc290ca16035057f7a980c9d35c3bef3b)  
**Reviewed tip:** 01a1974d938223d75391a6a064154ca5ae5cc801  
**Substantive commit:** 460220cb3fadd30a46bd253752a30b0b31f41cec  
**Report commit:** 01a1974d938223d75391a6a064154ca5ae5cc801  
**Proposal blob:** eec562abb69158be397be0d9f6afaf7c1494596a

## Verdict

**PASS WITH LIMITATIONS — ACCEPTED for the bounded documentary correction.**

The successor corrects all four blocking findings from the original review and addresses IR-05…IR-07 without changing the accepted semantic/build separation, REP-1 first-slice baseline, or any F1/F2/F3 contract. The proposed JCS-over-restricted-JSON profile is now internally coherent enough to present to the Owner as a decision candidate.

This verdict does **not** accept L2-CANON-1, D-1 or D-2. It accepts only the correction task's documentary output. Remaining limitations are editorial/source-provenance precision and explicitly deferred D-3/D-4 and adapter-resolution questions; they do not invalidate this bounded correction.

## Review evidence

1. **Branch and commit sequence — PASS.** GitHub confirms the task branch at 01a1974d. The substantive commit 460220cb has parent f85ff72e; the report commit 01a1974d has parent 460220cb. The stated base d40b945 is the parent of the issuance commit.
2. **Changed-file scope — PASS.** Compare from f85ff72e to 01a1974d reports 2 commits ahead, 0 behind, and exactly four changed paths: new corrected proposal, new Channel B report, appended CURRENT_STATE §20EW, and one status sentence in NEXT_ACTIONS row 139. The substantive commit changes only the proposal and state/action files; the separate report commit adds only the report.
3. **Protected refs — PASS.** Current branch heads remain main = 3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281 and development/v3-build = 53e63f9bfcfd5bea0061885a1238e953abba37ad.
4. **Protected documents — PASS.** At base and reviewed tip, blob identities are unchanged for DECISION_LOG.md, R18, CONTRACT-5, CONTRACT-6 and the R66-R3 consolidation. The original proposal, report and independent review are preserved. No decision-log entry was added.
5. **IR-01 — PASS.** artifact_kind_id and contract_version are absent from the hashed semantic value and remain the immutable kind-contract row key as R66-R3 §4.1 requires. The digest is stored on the row; the row key selects the row; identical semantic definitions in different rows can correctly have equal digests. The proposal does not claim the digest alone identifies a row.
6. **IR-02 — PASS.** §5.9 permits deterministic timezone/calendar/session identifiers and normalized instants, while rejecting naive local timestamps. R18 §3 Scope requires exact boundaries/inclusivity and timezone/calendar/session convention. The exact L2 member list and the division between L2 definition versus artifact request remain D-3, not silently omitted.
7. **IR-03 — PASS.** §6 states the correct equivalence relation: distinct JSON texts may canonicalize to identical bytes when they parse to the same accepted semantic value; non-semantic changes do not affect the digest; a semantic value change changes canonical bytes, assuming SHA-256 collision resistance.
8. **IR-04 — PASS.** §4.2 requires raw number-token inspection before numeric conversion and rejects -0, fractions, exponent forms and integers outside ±(2^53−1). The stricter rejection is explicitly a Pi Shadow profile rule above JCS. RFC 8785 Appendix B confirms JCS serializes IEEE-754 negative zero as JSON 0.
9. **IR-05 — PASS.** VG-ID is explicitly distinct from K-1 member-name grammar; the example identifier conforms. Validator semantic version conforms to VG-VERSION.
10. **IR-06 — PASS.** Stage E applies envelope-wide UTF-8/JSON, duplicate-name and Unicode-scalar checks; Stage L and Stage M apply number and semantic-schema restrictions only to semantic. non_semantic is never hashed and may contain null, fractions and large numbers subject to envelope-wide checks.
11. **IR-07 — PASS WITH EDITORIAL LIMITATION.** The official Unicode page was independently opened. UAX #15 revision 58 is Unicode 18.0.0, dated 2026-08-12; §1.2 Table 1 defines NFC as canonical decomposition followed by canonical composition; §1.3 describes the process; §4 UAX15-C2 covers processes testing whether text is in a normalization form. RFC 8785 §3.1 correctly states that JCS preserves Unicode string data as-is and does not normalize it. However, proposal §5.4 says “UAX #15 (§2: revision 58…” although §2 is “Notation”; revision/date/version are in the document header. It also says section numbering is unconfirmed although the page was verifiable. This is a non-blocking citation cleanup.
12. **Canonical example and digest — PASS.** Independently encoded the exact published canonical string as UTF-8: 385 bytes; SHA-256 24998aed5b29c350ab2b467336d8baa9c651706cba57e0225e1602923a4fc78a. Independently reproduced all four listed semantic-difference digests:
    - DF-1: 1d11e4ef28ef0665d53827a8d2b79d7a54c1d9e561711094156bd205585eb0a0
    - DF-2: 404941643eac22cc30ea2e6cb85c17910e93472fdb32d5770cdcb37e6e1dc62d
    - DF-3: 814ec1d358c72dd4c3dcd209f2dc6be0b5cf724becabb21ac3ed865b5c46664e
    - DF-4: 4cd3e7c19adc892335493c2f1b16905c47118342f77ed4ffb414972411e78d87
    This independently verifies the exact canonical byte string, digest and four mutations. EQ-1/EQ-2/EQ-3 and rejected-input cases are described in §7.3–§7.5 and reported as scratch-calculation results; because full raw equivalent-input texts and the scratch script are not committed, those additional runs remain implementer-reported.
13. **Standards — PASS.** Primary sources checked directly: RFC 8785 §§1, 3.1, 3.2.1–3.2.3 and Appendix B; RFC 7493 §§2.1–2.3; RFC 8259 §§2–4; RFC 8949 §§4.2.1–4.2.3 and 5.6; UAX #15 revision 58 header, §1.2 Table 1, §1.3 and §4/UAX15-C2; and the ECMAScript Number::toString algorithm referenced by JCS.
14. **Earlier repository sources — PASS WITH IMPLEMENTER DEVIATION.** This reviewer directly read R66-R2 §§4.1–4.5, 5.3–5.4 and 8; R66-R3 §§4.1–4.4; CONTRACT-6 §§4, 7.2–7.3 and 17; R18 §3; and DL-079/DL-080/DL-083. Claude's report says R66-R2 and most of CONTRACT-6 were not re-read during implementation. That is a task-execution deviation, but no conflict affecting this corrected canonicalization proposal was found in the cited sections.
15. **Local pre-commit evidence — PASS WITH LIMITATION.** Full staged-diff reads, cmp, actual hook, privacy scan and git diff --cached --check are reported for both exact staged states. These local commands and scratch-file comparisons cannot be independently re-run from GitHub and remain implementer-reported.
16. **Out-of-scope activity — PASS WITH LIMITATION.** GitHub changes are documentation-only. The report states that SQL/DDL, PostgreSQL, tests, Lab, runtime, host and data access were not used; no such environment was accessed in this review.

## Non-blocking clarifications

- **IR-07 citation:** in §5.4, replace the erroneous “§2” parenthetical and stale “section numbering not confirmed” note with the verified header and precise references: UAX #15 revision 58 / Unicode 18.0.0 / 2026-08-12; §1.2 Table 1; §1.3; §4 UAX15-C2. This does not change the NFC-or-reject rule.
- **Alternative G cross-reference:** §9 refers to §6.1, but §6 has no §6.1 subsection. Correct the cross-reference to §6.
- **Equivalent-input evidence:** for stronger reproducibility, include complete EQ-1/EQ-2/EQ-3 input texts or compact exact-diff representations in a future substantive revision. Current descriptions explain the claimed equivalence but do not permit independent rerunning of each variant.
- **Envelope wording:** E-5 says non_semantic may contain “any well-formed JSON value”; qualify this as any JSON value subject to Stage E's envelope-wide UTF-8, duplicate-name and no-lone-surrogate constraints.
- **Adapter file selection:** §3.3 leaves local L2 file selection for a row key open. R66-R2 §4.2 previously proposed resolving a local file from the row pair without branch/tag/URL/registry lookup, and R66-R3 §4.2 retains the local-definition-file/digest-check concept. Those remain proposal context, not an Owner-accepted mechanism. Distinguish “not selected/accepted here” from “no earlier proposal exists.”

These are editorial/evidence clarifications only. They do not require another task before Owner consideration of D-1/D-2, but should be corrected in the next natural revision before the proposal is treated as a final reference document.

## Owner-reserved items and unchanged status

- D-1 and D-2 remain OWNER DECISION REQUIRED. This review does not choose JCS, deterministic CBOR, -0 rejection, normalization policy or the other stricter profile rules on the Owner's behalf.
- D-3 remains OPEN: actual semantic member list, per-member grammars/enums, sets/scales and timezone/calendar/session values, and which R18 scope dimensions belong in L2 versus the artifact request.
- D-4 remains OWNER-RESERVED: whether canonicalization version must also be visible from the kind-contract row.
- Local L2 file resolution for a row key remains open; earlier R66-R2/R66-R3 text is proposal context only.
- F2-R-11d remains a flag; CONTRACT-6 was not changed.
- O-2 remains BLOCKED; CONTRACT-6 remains PROPOSED; no implementation or Production authority is granted.
- NEXT_ACTIONS item 139 remains open pending Owner decisions and D-3. Nothing is OWNER-ACCEPTED by this review.

Historical statuses remain unchanged. This review accepts only the bounded R66-L2-C1 correction. No recursive review-record task is requested. The next meaningful action is the Owner's consideration of D-1/D-2 with the corrected proposal as a candidate; editorial cleanups can be folded into the next substantive documentation revision. No implementation, SQL/DDL, tests, database, Lab, runtime, host, data, infrastructure or Production activity is authorized.
