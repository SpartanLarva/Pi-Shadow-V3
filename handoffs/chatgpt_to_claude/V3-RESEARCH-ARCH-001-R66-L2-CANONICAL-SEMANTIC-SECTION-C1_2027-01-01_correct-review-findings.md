# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1 — Correct independent-review findings

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1  
**Date issued:** 2027-01-01  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P1  
**Base:** `d40b945cc290ca16035057f7a980c9d35c3bef3b` (includes the original task branch tip `7ff1d934442b0ada9baefa06a33cf2844a732ed3` and its independent review).

## Objective

Produce an append-only corrected successor to the R66-L2 canonical semantic-section proposal, addressing independent-review findings IR-01…IR-07. Preserve the useful JCS-over-restricted-JSON candidate for Owner consideration, but do not make D-1/D-2 decisions or authorize implementation. The result remains **PROPOSED — OWNER DECISION REQUIRED**.

## Governing sources

- Independent review: `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-INDEPENDENT-REVIEW.md` on review commit `d40b945cc290ca16035057f7a980c9d35c3bef3b`.
- Original proposal and report at task tip `7ff1d934442b0ada9baefa06a33cf2844a732ed3`.
- R66-R3 consolidation §4.1–§4.4, especially §4.1 (semantic-section boundary) and §4.2 (digest relationships).
- R18 §3–§5, especially semantic identity dimensions and scope timezone/calendar/session convention.
- DL-079 S-2(i)–(iii), DL-080 S-3 and DL-083 S-6.
- R66-R2 §§4.1–4.5, 5.3–5.4 and 8; CONTRACT-6 §§4, 7.2–7.3 and 17 (the independent reviewer has read these relevant sections directly).
- Official RFC text: RFC 8785, RFC 7493 and RFC 8949; Unicode UAX #15 for NFC. Use official primary sources and exact references.

## Required corrections

1. **IR-01 — Keep the semantic-section boundary aligned with R66-R3 §4.1.**
   - `artifact_kind_id` and logical `contract_version` are already the kind-contract row key `(artifact_kind_id, contract_version)`; do not duplicate them as members of the hashed semantic section.
   - The hashed semantic section contains the conformance definition and validator contract id/semantic version as classified by R66-R3 §4.1.
   - Remove those two fields from the worked semantic example and any normative list of semantic-section members.
   - If any human-readable copy is retained outside the hashed section, label it non-authoritative metadata; do not add a new binding or schema mechanism. Explain how the row's immutable key and `definition_digest` associate the definition with the correct kind-contract row.

2. **IR-02 — Preserve R18 scope identity.**
   - Do not prohibit timezone/calendar/session identity from the semantic model.
   - Distinguish ambiguous local timestamps from explicit timezone/calendar/session identifiers and normalized instants.
   - Specify that naive local timestamps are invalid, while the semantic model may declare deterministic, explicit representations for applicable timezone, calendar and session conventions.
   - The exact L2 member list remains D-3 and is not to be finalized in this task.

3. **IR-03 — Correct the digest-equivalence statement.**
   - Remove the claim that two different texts cannot map to the same digest.
   - State the intended equivalence relation: different JSON texts that parse to the same accepted semantic value canonicalize to the same bytes; changes confined to `non_semantic` do not affect the digest; a semantic-value change that changes the canonical semantic value changes the canonical bytes (with SHA-256 collision resistance assumed).
   - Invalid/ambiguous inputs are rejected.

4. **IR-04 — Define lexical number validation before lossy parsing.**
   - Keep the current proposal to reject `-0`, fractional tokens and exponent tokens, and keep the safe integer range, unless the original proposal's exact D-2 choice is shown to be impossible.
   - Specify that the input-validation stage must preserve/inspect raw JSON number lexemes before conversion to a host numeric type. It must reject lexical `-0`, every fraction/exponent form and values outside ±(2^53−1), before JCS serialization.
   - Explain that JCS itself serializes negative zero as `0` (RFC 8785 Appendix B); the stricter rejection is a Pi Shadow profile rule, not a JCS rule.
   - If a parser cannot expose raw number tokens or reject them during tokenization, it is unsuitable for this validation contract. This is specification text only; do not implement or test a parser.

5. **IR-05 — Make the worked identifier example consistent.**
   - V-1 currently says `validator.contract_id` is a K-1-style identifier, but the example uses dots/hyphens excluded by K-1.
   - Either define a separate value grammar explicitly as a proposal or change the example to a value that satisfies the stated grammar. Do not silently leave a contradictory example.

6. **IR-06 — Separate semantic validation from envelope/non-semantic validation.**
   - State exactly which §4.1 restricted data-model and semantic-schema rules apply only to the `semantic` value.
   - Define the generic parse/UTF-8/I-JSON and duplicate-key requirements for the entire envelope, including `non_semantic`.
   - Clarify whether `non_semantic` may contain values (such as null or fractional numbers) excluded from `semantic`, and ensure such values never enter the digest. Keep duplicate-key and malformed-document handling fail-closed.
   - Do not make `non_semantic` content part of semantic identity.

7. **IR-07 — Ground the NFC rule.**
   - Cite the official Unicode Standard Annex #15 revision/date and exact section(s) defining NFC.
   - State whether the NFC validity check applies to semantic string values only or also to non-semantic metadata; be explicit.
   - JCS itself performs no Unicode normalization and requires preservation of string data as-is; retain that distinction.

## Example and verification

- Rework the complete example after removing row-key fields from the hashed semantic value.
- Recompute and report the exact UTF-8 byte count, canonical bytes, SHA-256 command and actual output.
- Recheck at least two semantically equivalent textual inputs and at least two semantic differences. Ensure the equivalence examples are correctly described.
- Include explicit rejected examples for duplicate keys, `-0`, fractional/exponent tokens, null in the semantic section, non-NFC semantic text and out-of-range integers.
- A standard local SHA-256 tool is required for the digest. Any scratch calculation must be described as a calculation aid, not as a canonicalizer or test suite.

## Restrictions

- Documentation and standards research only. No SQL/DDL, code, adapter, validator, database, PostgreSQL, Lab, runtime, host, real/guarded data or Production activity.
- No new dependencies, libraries, registries, services, persistence, schemas, fields or infrastructure.
- Do not change CONTRACT-6, CONTRACT-5, R18, R20, DECISION_LOG.md or accepted decisions.
- Do not change F1/F2/F3 signatures, result codes, field mapping, check order or lock order.
- Do not reopen semantic/build identity separation, REP-1, S-7 or the accepted S-2 decisions.
- Do not turn the proposal into an accepted baseline. D-1/D-2 remain Owner decisions; D-3 remains open; D-4 remains Owner-reserved.
- Preserve the original failed proposal, report and independent review. Create a corrected successor proposal and a separate Channel B report.
- Keep the F2-R-11d note as a flag only; do not edit CONTRACT-6.
- Do not create a recursive review-record task.

## Expected deliverables

1. New `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL-C1.md`.
2. New `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1-REPORT.md`.
3. Update CURRENT_STATE.md and NEXT_ACTIONS.md only to reflect verified completion/status of this correction; row 139 remains open pending Owner decision on D-1/D-2 and must not be marked accepted.

## Acceptance criteria

1. IR-01…IR-04 are fully corrected with no conflict against R66-R3 §4.1 or R18 §3.
2. IR-05…IR-07 are clarified without broadening the architecture or silently making Owner decisions.
3. The canonicalization contract specifies deterministic bytes for every permitted semantic value and fail-closed handling at the lexical parsing boundary.
4. The example and digest are independently reproducible from the published exact bytes.
5. Official RFC and Unicode references are accurately cited with stable identifiers, exact clauses and URLs; no source-file hash is claimed unless a source file was actually downloaded.
6. Semantic/build separation, the digest boundary, accepted S-2 decisions, REP-1, S-7 and all safety boundaries remain unchanged.
7. No protected contract, decision or implementation file is modified.
8. The successor remains PROPOSED — OWNER DECISION REQUIRED; no decision-log entry is added.
9. Complete staged diffs are read before each commit; actual pre-commit hook, privacy scan and `git diff --cached --check` run on each exact staged state; no bypass.
10. The report is committed separately and accurately records source provenance, commit order, paths, checks, digest evidence and remaining Owner-reserved items.

## Required verification

- Verify the task branch still has the stated base before writing; stop on unexpected remote changes.
- Read the exact cited repository source sections and official standards needed for the corrections.
- Verify the example digest from exact bytes with a standard local SHA-256 tool.
- Review the complete staged diff before each commit; run the actual hook, privacy scan and `git diff --cached --check` on the exact staged state.
- Verify the complete diff contains only the successor proposal, report and any necessary state/action updates; protected files remain unchanged.
- Report every check actually run; no implied tests or environment evidence.
