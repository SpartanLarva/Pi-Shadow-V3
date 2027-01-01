# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION — Define the canonical form of the L2 semantic section

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION
**Date issued:** 2027-01-01
**Issued by:** ChatGPT (architectural integrator)
**Priority:** P1

## Objective

Produce a source-backed, documentation-only proposal for the exact canonical byte representation of the semantic section of an L2 definition, so its SHA-256 can be stored as `definition_digest` under the Owner-accepted S-2(i)/(iii) decisions. Compare mature existing canonicalization standards and recommend the smallest deterministic, versioned solution. This task proposes a contract; it does not make the Owner's final choice or authorize implementation.

## Context

Canonical repository: `SpartanLarva/Pi-Shadow-V3`.

Base and task-branch starting point: `f86e4404f6510273243a8293bbda4f035b45f027`. Create a new task branch from this exact commit and stop if the base or remote state differs.

Governing decisions and sources:
- DL-079 S-2(i)–(iii): immutable kind-contract row includes `format_contract_id`, `format_contract_version`, and `definition_digest`; the digest is SHA-256 of the canonical semantic section; semantic conformance definition is separate from validator implementation/build/release identity.
- DL-080 S-3: F2 compares the supplied format pair with the pair in the slot-referenced kind-contract row after exact replay; this task must not change that decision.
- DL-083 S-6: O-2 evidence gate and CAT-1e / PRV-1 limitations; no closure.
- R66-R3 consolidation §4.1–§4.4, especially §4.4 (undefined canonical form).
- R66-R2 integrated proposal §§4.1–4.5, §5.3–§5.4 and §8.
- CONTRACT-6 §§4, 7.2–7.3 and §17.
- R18 canonicalization and semantic identity requirements; inspect the exact relevant R18 clauses from the repository.
- DL-077 WP-1…WP-7: search for mature solutions and proven patterns before inventing a format; conceptual reuse is not adoption of a dependency or product architecture.

The current unresolved question is byte-level canonicalization of the L2 semantic section. The following are already Owner-accepted and are not open for reconsideration in this task:
1. The semantic section is immutable and digest-bound.
2. A semantic conformance change creates a new logical contract version and digest.
3. Validator semantic version belongs inside the semantic section because it determines verdict semantics.
4. Validator implementation/build/package/release identity is outside the semantic identity and is pinned in the adapter release manifest.
5. Non-semantic metadata (comments, packaging, formatting outside the semantic section) must not affect `definition_digest`.
6. The L2 file may carry both semantic and non-semantic material, but the digest covers only the canonical semantic section.
7. No per-generation validator provenance, multiple-format persistence or representation-identity mechanism is commissioned (S-7 remains FUTURE CANDIDATE).

## Scope

1. Read only the relevant source sections above and any exact standards necessary to assess canonical serialization.
2. Compare at least two mature, established deterministic serialization/canonicalization approaches that are suitable candidates for a structured semantic definition (for example, canonical JSON and deterministic CBOR, or another well-supported standard if better). Use official specifications as primary sources. Record stable identifiers, exact relevant clauses and source URLs; if source files are downloaded, record their SHA-256. Do not rely on blog summaries as the authority.
3. Recommend one minimal approach, or explain why neither is suitable. The proposal must define:
   - the semantic-section data model and its boundary within L2;
   - canonicalization algorithm and version identifier;
   - object/field ordering;
   - arrays and order significance;
   - string encoding and Unicode treatment;
   - number representation and allowed numeric domain;
   - null, absent, not-applicable and default handling;
   - booleans and enumerations;
   - duplicate-key and invalid-input handling (fail closed);
   - treatment of validator contract id and semantic version;
   - exclusion of validator build/release, comments, packaging and non-semantic metadata;
   - exact bytes over which SHA-256 is calculated;
   - how future canonicalization-version changes are represented without silently changing existing digests.
4. Provide a compact, fully worked example: semantic input, canonical UTF-8 bytes or exact byte sequence, SHA-256 digest, and at least two examples showing semantically equivalent input normalizes identically and semantically different input does not. Verify the digest with a standard local tool and report the exact command and output. This is a documentation calculation, not a software implementation or test suite.
5. Identify edge cases and failure modes, especially Unicode normalization, floating-point ambiguity, duplicate keys, omitted/default fields and unordered collections. Prefer constraining the data model over inventing complex canonicalization behavior.
6. State clearly what remains Owner-reserved and what is merely a recommendation. Do not present the recommendation as accepted until the Owner explicitly accepts it.
7. Record the result in one new review/proposal document and one Channel B report. Update CURRENT_STATE.md and NEXT_ACTIONS.md only if verified state/priority changes; item 139 should remain open pending Owner decision on the proposed canonical form. Do not create a new decision-log entry unless the Owner accepts a choice.
8. Note the existing non-blocking CONTRACT-6 review observation: case F2-R-11d describes a changed kind-contract pair after registration, which conflicts with the accepted immutability of the referenced kind-contract row. Do not silently edit CONTRACT-6 in this task. If the proposal document is updated, simply flag that the case should be removed or reframed before any future implementation-test task; no new test mechanism is authorized.

## Restrictions

- Documentation and standards research only. No SQL/DDL, code, adapter, validator, database, PostgreSQL, Lab, runtime, host, real/guarded data or production activity.
- No new dependencies, libraries, registries, services, persistence, schemas, fields or infrastructure.
- Do not change CONTRACT-6, CONTRACT-5, R18, R20 or accepted decisions.
- Do not change F1/F2/F3 signatures, result codes, field mapping, check order or lock order.
- Do not reinterpret semantic versus build identity or move validator build/release into the semantic section.
- Do not hash the entire L2 file if it contains non-semantic metadata; the Owner-accepted digest scope is the canonical semantic section only.
- Do not define multiple physical representations, validator per-generation provenance or other S-7 mechanisms.
- Do not make an Owner decision. Present the recommended canonical form and alternatives with consequences, then leave it PROPOSED / OWNER DECISION REQUIRED.
- Preserve all historical evidence and prior review verdicts. Do not create recursive review-record tasks.

## Expected deliverables

1. New `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL.md` containing the comparison, recommendation, complete canonicalization contract, worked examples and open decisions.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-REPORT.md`.
3. Any necessary append-only CURRENT_STATE/NEXT_ACTIONS updates, with no change to row 139's waiting-for-Owner nature unless the proposal itself changes priority.

## Acceptance criteria

1. Every normative requirement is traceable to DL-079, R18, R66-R3 or the accepted S-2 decisions; proposals are clearly distinguished from accepted decisions.
2. At least two established standards are compared using official primary sources and the trade-offs are accurate.
3. The recommended format specifies a deterministic byte sequence for every permitted semantic input and fails closed on invalid or ambiguous inputs.
4. The semantic section's boundary is explicit; validator semantic version is included, while build/release and non-semantic metadata are excluded.
5. The SHA-256 calculation is reproducible from the exact published byte sequence and command output; equivalent inputs yield identical canonical bytes and digest.
6. Canonicalization versioning and future evolution preserve prior digest meaning and do not silently reinterpret existing kind-contract rows.
7. No new database, persistence, dependency, infrastructure or implementation is introduced.
8. CONTRACT-6 and all earlier contracts/decisions remain unchanged; the F2-R-11d issue is flagged accurately but not modified.
9. The document is clearly PROPOSED / OWNER DECISION REQUIRED and does not authorize implementation.
10. Complete staged diffs are read before each commit; actual pre-commit hook, privacy scan and `git diff --cached --check` run on each exact staged state; no bypass.
11. The report is committed separately after the substantive proposal and accurately records paths, commit SHA, checks, source provenance and remaining risks.

## Required verification

- Verify exact branch base and remote tip before writing.
- Verify official standard references and record exact URLs / identifiers and any downloaded-source hashes.
- Recompute the example digest from the exact canonical bytes using a standard local SHA-256 tool; include command and actual output.
- Check examples for deterministic equivalence and semantic distinction.
- Review the complete staged diff before each commit; run actual hook, privacy scan and `git diff --cached --check`.
- Verify protected files and all existing contracts/decision records are unchanged.
- Report all checks actually run; no implied tests or environment evidence.
