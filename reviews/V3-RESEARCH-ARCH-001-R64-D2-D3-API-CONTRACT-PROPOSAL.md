# V3-RESEARCH-ARCH-001 — D2 canonical encoding and D3 initial writer contract proposals

**Status:** PROPOSED — OWNER DECISION REQUIRED; NOT IMPLEMENTATION AUTHORIZATION  
**Date:** 2026-12-31  
**Basis:** DL-032–DL-040, DL-044, DL-063–DL-071; accepted R18; R20 §§2–6 and 11–18 as accepted under DL-036; F1 accepted contract DL-070. R43 is a non-normative reference only.

## 1. Decisions requested

This proposal asks the Owner to accept or revise:

- **D2:** canonical byte encoding for artifact requests and SPECs.
- **D3-P-A:** exact public API and behavior contract for F2 register_generation and F3 finalize_generation.
- **D3-P-B:** exact public API and behavior contract for the minimum research lifecycle writers R1, R3, R3b, R4, R5, R5b and R8.

Acceptance would authorize subsequent bounded source/test tasks under DL-063 where the accepted contract is sufficiently specified. It would not authorize schema changes, DDL execution, new database/Lab resources, guarded-data reads, real-data reads, loader-root/configuration changes, deployment or Production activity.

R43 is **PROPOSED — NOT APPROVED; NOT EXECUTED**. It is used only to locate prior candidate semantics. No R43 DDL, signature or result choice becomes normative unless explicitly accepted here or separately accepted by the Owner.

## 2. D2 — canonical byte encoding

### 2.1 Recommended option

Adopt **UTF-8 canonical JSON**, profile identifier rss-json-utf8-v1, for canonical artifact request objects and canonical SPEC objects.

This is preferred over bespoke framed binary encoding because it is inspectable, language-neutral and straightforward to test with a byte-exact conformance corpus. The canonical bytes—not a re-serialized approximation—are the identity input.

### 2.2 Normative encoding rules proposed

1. **Root and values.** A canonical document is one JSON object. Allowed values are objects, arrays, strings, booleans, null and integers. JSON floating-point numbers, NaN and Infinity are forbidden. Decimal-valued fields are represented as strings under a field-specific decimal contract.
2. **UTF-8.** Encode Unicode scalar values as UTF-8, without BOM. Reject invalid Unicode and unpaired surrogate values. Strings and object keys must already be NFC; reject non-NFC input rather than silently normalizing semantic input.
3. **Object keys.** Keys are unique and sorted by their UTF-8 byte sequence in ascending lexicographic order. Duplicate keys must be rejected before construction of the canonical object; a parser that silently keeps one duplicate is not an acceptable canonicalizer input path.
4. **Whitespace.** Emit no insignificant whitespace. Use exactly colon between key/value and comma between members/elements. Emit no trailing newline.
5. **Strings.** Emit non-control Unicode characters directly as UTF-8. Escape quotation mark and reverse solidus with a preceding reverse solidus. Encode U+0000–U+001F as lowercase-hex Unicode escapes. Do not escape solidus or printable non-ASCII characters.
6. **Integers.** Use base-10 notation, no leading plus, no leading zero except zero, and no exponent. Negative zero is forbidden; zero is encoded as 0.
7. **Decimals.** Encode decimal values as JSON strings, never binary floats. The canonical decimal grammar is optional minus, integer part and optional fractional part; no exponent, no leading plus, no leading zero except zero, and no trailing fractional zero. A zero value is 0; negative zero is 0. If a domain's scale is semantically significant, its field contract must instead declare a fixed-scale string representation and version it explicitly.
8. **Arrays.** Preserve array order. An array that semantically represents a set must be declared set-valued by its field contract and sorted by canonical encoded member bytes; the generic canonicalizer must never reorder arrays.
9. **Defaults and nulls.** Do not insert defaults. Missing, null and explicit values remain distinct unless the field contract explicitly defines otherwise. A not-applicable field is represented according to its schema, not silently omitted.
10. **Time values.** Time fields use a field-declared canonical string form. Timestamps use UTC RFC 3339 with Z, seconds required and fractional seconds only when non-zero, with trailing fractional zeros removed. Timezone-naive timestamps are rejected.
11. **Byte values.** Byte sequences included as semantic fields are lowercase hexadecimal strings with even length; field contracts define expected byte length and digest algorithm.
12. **Identity.** artifact_key = SHA-256(canonical_request_bytes); spec_id = SHA-256(canonical_spec_bytes). SHA-256 output is the exact 32-byte digest used by the existing digest representation. No digest is computed from pretty-printed or reconstructed content.
13. **Versioning.** The profile identifier and identity-contract version are recorded with every artifact identity. Any change to these rules creates a new canonicalization profile identifier and must not silently reuse old keys.

### 2.3 Trusted canonicalizer boundary

The trusted canonicalizer builds one in-memory canonical request object. From that same object it produces both canonical bytes and F1's structured p_parents array. It must not accept a separately supplied parent array. This preserves R43 §7.12's trusted-writer obligation and DL-070's F1 input shape.

PostgreSQL verifies key = SHA-256(bytes) and verifies structured slot-parent rows against later calls. It does **not** parse canonical bytes and therefore cannot prove that a consistently faulty canonicalizer encoded the same parents in both representations. A byte-exact conformance corpus and an independent offline verifier are required canonicalizer acceptance tests; they are not database guarantees.

### 2.4 Alternatives

- **Option B — framed binary:** potentially compact, but requires a bespoke cross-language type/length framing specification and tooling. Not recommended for the first profile.
- **Option C — another established canonical JSON standard:** acceptable if the Owner prefers it, but it must be selected by exact standard/version and tested for the same semantic constraints above. Do not combine incompatible canonicalization rules.

**Recommendation:** accept option A as stated, with profile rss-json-utf8-v1.

## 3. D3-P-A — F2/F3 artifact-generation lifecycle contract

### 3.1 Public signatures proposed

Retain the R43 candidate signatures, subject to the normative rules below:

~~~
rss.register_generation(
  p_artifact_attempt_id uuid, p_fence_token bigint,
  p_content_digest rss.digest_bytes, p_content_digest_alg rss.digest_alg_id, p_byte_length bigint,
  p_format_contract_id rss.opaque_ref, p_format_contract_version rss.version_label,
  p_payload_locator_ref rss.opaque_ref, p_payload_storage_generation rss.opaque_ref,
  p_completeness_class text, p_scope_interval tstzrange,
  p_seam_policy_version rss.version_label, p_seam_reconciliation_result text,
  p_parent_generation_ids uuid[],
  p_recovers_generation_id uuid,
  p_verified_at timestamptz
) RETURNS rss.op_result

rss.finalize_generation(
  p_artifact_generation_id uuid, p_fence_token bigint
) RETURNS rss.op_result
~~~

These signatures are proposals, not accepted API authority. No additional parameters or helper writer are implied.

### 3.2 F2 register_generation proposed semantics

1. P0 rss.barrier_open() is the first executable statement and returns REJECTED_RESTORE_BARRIER before locks or validation.
2. Lock order is slot → artifact attempt → generations in ascending ID order. Validate that the attempt exists, belongs to the supplied fence/current slot, is current and latest-state RUNNING, and that the slot is OPEN. Check the fence only after the required locks.
3. One generation may be registered per artifact-production attempt. The attempt's immutable artifact key and slot identity are authoritative; the caller cannot supply a different key or alter request identity.
4. Resolve parent generation IDs by ordinal against immutable slot-parent rows. The number of IDs must equal slot.parent_count. Every referenced generation must be latest-state FINALIZED and match the corresponding parent artifact key and content digest. Insert artifact_parent rows by copying role/key/digest from slot-parent rows, not from caller-provided identity values.
5. Validate digest algorithm, byte length, format contract, completeness class, scope interval, seam metadata and payload references against the artifact-kind contract. The exact allowed values and cross-field predicates must be enumerated in the F2 contract; unknown values fail closed. No payload file I/O occurs inside F2.
6. The caller must complete publication and read-back verification before F2. F2 records the caller's verification assertion and timestamp; it does not claim that PostgreSQL independently read or verified the file. R20's no-replace publication, durability and read-back rules remain outside the transaction.
7. Enforce R20 recovery lineage: where a post-restore QUARANTINED generation requires recovery, the caller must identify the most recent unresolved quarantined predecessor; otherwise the recovery reference is NULL. The exact predicate must be traced to accepted R20 text and verified against the actual schema before implementation.
8. Insert the candidate generation in DRAFT, its resolved parent rows and its first DRAFT transition atomically. Do not finalize in F2.
9. For the same artifact key, a candidate with a different content digest follows DL-044's fail-closed conflict path: call F5 in the same transaction with CONTENT_DIGEST_MISMATCH, preserve both generations, close the current attempt as specified by accepted F5, enter CONFLICT_HOLD, and commit. Do not overwrite or replace the prior generation. A same-digest candidate is registered as DRAFT; F3 decides reuse/finalization.
10. F2 performs no file I/O, economic selection, outcome creation or Production action.

**F2 result proposal:** REJECTED_RESTORE_BARRIER, REJECTED_NO_SUCH_ATTEMPT, STALE_FENCE, REJECTED_ATTEMPT_NOT_RUNNING, REJECTED_SLOT_NOT_OPEN, REJECTED_PARENT_MISMATCH, REJECTED_FORMAT_CONTRACT, REJECTED_COMPLETENESS, REJECTED_RECOVERY_LINK, REGISTERED, CONFLICT_HOLD. REGISTERED returns the new artifact_generation_id; CONFLICT_HOLD returns the F5 incident ID; ordinary refusals return only result_code. Persisted missing/foreign entities and constraint violations must receive explicit class-23 behavior where the final contract defines them. Malformed caller arguments raise 22023 only for named invocation-only cases under DL-064/DL-066.

**F2 retry gap requiring explicit resolution:** R43's candidate signature has no idempotency key and says no generation yet for the attempt. R18 §8 requires same-key/same-payload replay for create operations, but the F2 signature has no such key. Recommendation: use the unique artifact-attempt parent as operation identity. An exact repeat of the same immutable F2 request returns the already registered generation without a second write; any different request for that attempt returns REJECTED_GENERATION_ALREADY_REGISTERED with no mutation. The exact comparison fields and persisted-state integrity boundary must be specified. This is a proposed clarification, not a claim that R43 already decides it.

### 3.3 F3 finalize_generation proposed semantics

1. P0 first; then lock slot → attempt → generation and validate current fence, current RUNNING attempt, OPEN slot, DRAFT generation, complete parent lineage and eligible completeness.
2. If the slot has no FINALIZED generation, append DRAFT → FINALIZED, update the generation projection, append RUNNING → SUCCEEDED for the owning artifact attempt and set is_current=false, all atomically. Return FINALIZED with the generation ID.
3. If another FINALIZED generation exists in the same slot with the same content digest, do not overwrite or supersede it. Return REUSED_FINALIZED with the existing generation ID. The candidate DRAFT remains preserved for explicit disposition; F3 does not silently delete it or rewrite history.
4. If another FINALIZED generation exists with a different content digest, invoke F5 with CONTENT_DIGEST_MISMATCH in the same transaction, preserve the candidate DRAFT and prior FINALIZED generation, abort the owning attempt and enter CONFLICT_HOLD. Return CONFLICT_HOLD with incident ID. No replacement/supersession is available under DL-044.
5. A repeated call after the same generation is already FINALIZED is a no-write replay returning FINALIZED and that generation ID. It must not append a second transition.
6. The partial unique FINALIZED-per-slot constraint remains a backstop. Any losing concurrent transaction rolls back; no two FINALIZED generations may commit for one slot.

**F3 result proposal:** REJECTED_RESTORE_BARRIER, REJECTED_NO_SUCH_ATTEMPT, STALE_FENCE, REJECTED_ATTEMPT_NOT_RUNNING, REJECTED_SLOT_NOT_OPEN, REJECTED_GENERATION_NOT_DRAFT, REJECTED_PARENT_NOT_FINALIZED, REJECTED_INCOMPLETE_ARTIFACT, FINALIZED, REUSED_FINALIZED, CONFLICT_HOLD. Ordinary refusals return only result_code; the success/conflict outcomes return the generation ID or incident ID as applicable. Exact result fields and SQLSTATE mapping must be pinned in the accepted successor contract.

### 3.4 F2/F3 acceptance evidence

- Byte-exact source-to-contract traceability and complete result/SQLSTATE matrices.
- Focused offline source tests and mutation checks for every guard, ordering rule and result-field mapping.
- PostgreSQL parse and same-existing-Lab runtime tests under a separate scoped authorization, including parent mismatch, recovery link, same/different digest, replay, no-write assertions, F4/F5 interaction and two-session slot/fence races.
- Catalog/ACL before/after evidence and no unrelated object delta.
- No real or guarded data; synthetic data only for mechanical tests.

## 4. D3-P-B — research lifecycle writer contract

P-B covers only R1, R3, R3b, R4, R5, R5b and R8 needed for the initial research-only vertical slice. R2, R6, R7, F7, F8 and all outcome/confirmation/economic/Production workflows remain out of this package.

### 4.1 R1 — create cycle

- Signature proposal: rss.create_cycle(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_header jsonb) RETURNS uuid.
- Validate the complete cycle header: workflow grammar, research objective, bounded discovery period, data contract, code/environment identities, pre-cycle history digest, candidate-generation rule/version and promotion rule/version.
- Create the cycle and its first NULL → OPEN transition atomically.
- Same idempotency key + same canonical bytes returns the same cycle ID without a second row/transition; same key + different bytes is a hard idempotency conflict, proposed as SQLSTATE 23000 with no new cycle/transition. Canonical bytes are generated under D2.
- Cycle-defining fields remain amendable only before the first disposition, with any permitted correction separately audited. R2 is not included in this RS-0 package; therefore the RS-0 path does not amend headers after creation.

### 4.2 R3 — create candidate cell

- Signature proposal: rss.create_cell(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_cycle_id uuid, p_coordinates jsonb, p_evidence_window_ref rss.opaque_ref, p_generated_by_research_attempt_id uuid) RETURNS uuid.
- Require an OPEN cycle and a valid discovery attempt belonging to that same cycle; no caller-supplied cycle/attempt mismatch is accepted.
- Coordinates are a canonical object and receive a content digest under the declared profile. A cycle cannot contain duplicate coordinate identity.
- Same idempotency key + same bytes replays the cell ID; same key + different bytes is a hard conflict, proposed as SQLSTATE 23000 with no new cell. The full enumerated candidate universe is recorded, not only promoted candidates.
- The cell records the evidence-window reference and generating research attempt. It does not itself evaluate, promote or economically rank the candidate.

### 4.3 R3b — dispose candidate cell

- Signature proposal: rss.dispose_cell(p_cell_id uuid, p_disposition text, p_reason rss.reason_code, p_sufficiency text, p_descriptive_results jsonb, p_evaluated_by_research_attempt_id uuid) RETURNS rss.op_result.
- Lock cycle then cell. Require the cell belongs to the cycle, no prior disposition exists, and the evaluating attempt belongs to the same cycle and is in an allowed active/terminal state defined by the contract.
- Allowed dispositions: PROMOTED, NOT_PROMOTED, INSUFFICIENT_DATA, EVALUATION_FAILED. Allowed sufficiency labels: SUFFICIENT, INSUFFICIENT, NOT_ASSESSED; the final contract must define valid disposition/sufficiency combinations.
- The promotion rule ID/version must equal the cycle's predeclared rule. The first disposition freezes the cycle header in the same transaction. Each cell receives exactly one immutable disposition.
- descriptive_results may contain descriptive diagnostics only. It must not encode p-values, PF/ROI-based Factory selection, economic selection, confirmation claims or Production recommendations in RS-0.
- A repeated disposition is a no-write business refusal; it must not overwrite the first decision.

### 4.4 R4 — create immutable SPEC

- Signature proposal: rss.create_spec(p_idempotency_key rss.opaque_ref, p_canonical_spec bytea, p_cycle_id uuid, p_source_cell_id uuid, p_fields jsonb) RETURNS rss.digest_bytes.
- Require a PROMOTED cell in the same cycle and no existing SPEC for that cell. Bind cycle ID and source cell ID inside canonical SPEC bytes.
- Compute spec_id = SHA-256(p_canonical_spec); do not accept a caller-selected digest. The SPEC is immutable and content-addressed.
- Preserve all required R16 identity fields: hypothesis family, statistic, data/source/territory contract, scope and periods, code/protocol/environment identities, selection rule, pre-confirmation history and explicit assumptions/validity status.
- For RS-0, set inferential validity status to NOT_ASSESSED; creating a SPEC is not a statistical-validity claim.
- Same idempotency key + same canonical SPEC bytes returns the same spec_id; same key + different bytes is a hard conflict, proposed as SQLSTATE 23000 with no new SPEC.

### 4.5 R5 — create research-execution attempt

- Full typed signature proposal (field types follow the R43 research_execution_attempt record): rss.create_research_attempt(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_cycle_id uuid, p_spec_id rss.digest_bytes, p_purpose text, p_retry_of_research_attempt_id uuid, p_is_audit_replay boolean, p_protocol_identity rss.opaque_ref, p_code_identity rss.opaque_ref, p_environment_identity rss.opaque_ref, p_requested_data_interval tstzrange, p_data_role_ref rss.opaque_ref, p_reproducibility_inputs jsonb) RETURNS uuid.
- Require an OPEN cycle for RS-0 and purpose exactly DISCOVERY_SCAN; spec_id must be NULL under DL-040. No confirmation, calibration or outcome-producing attempt is admitted in RS-0.
- Bind code, environment, protocol, requested interval and reproducibility inputs to the attempt. A retry is a new attempt with a new ID and an explicit same-cycle retry link; it never takes over or reassigns an existing attempt.
- Same idempotency key + same canonical bytes returns the existing attempt; same key + different bytes is a hard conflict, proposed as SQLSTATE 23000 with no new attempt. Purpose is immutable and cannot be relabelled after creation.

### 4.6 R5b — transition research-execution attempt

- Signature proposal: rss.transition_research_attempt(p_research_attempt_id uuid, p_to_state text, p_reason rss.reason_code) RETURNS rss.op_result.
- Allowed edges: CREATED → RUNNING; RUNNING → SUCCEEDED; CREATED/RUNNING → FAILED; CREATED/RUNNING → ABORTED. Terminal states never return to RUNNING. FAILED/ABORTED require a reason.
- Append transition history and update the current-state projection atomically. No direct update/delete of history and no retry-in-place.
- Exact replay of the current terminal transition is a no-write replay; a different or illegal edge returns a defined business refusal. No generic exception conversion.

### 4.7 R8 — transition research cycle

- Signature proposal: rss.transition_cycle(p_cycle_id uuid, p_to_state text, p_alpha_allocation_ref rss.opaque_ref, p_reason rss.reason_code) RETURNS rss.op_result.
- Allowed edges: OPEN → CONFIRMATORY; OPEN → CLOSED; CONFIRMATORY → CLOSED; OPEN/CONFIRMATORY → ABORTED. No reopening.
- CONFIRMATORY requires a non-NULL predeclared alpha-allocation reference. CLOSED and ABORTED carry no alpha-allocation reference; ABORTED requires a reason.
- RS-0 uses only OPEN → CLOSED or OPEN → ABORTED; it does not enter CONFIRMATORY and does not create outcomes. Close requires every created cell to have exactly one disposition and every research attempt in the cycle to be terminal. A missing disposition or RUNNING attempt blocks close without mutation.
- Cycle transition history is append-only. A repeated exact terminal transition is a no-write replay; a conflicting or illegal transition is a defined business refusal.

### 4.8 P-B acceptance evidence

- Exact function signatures, result codes/fields and SQLSTATE matrix for each writer.
- Producer/consumer and caller traceability for cycle, cell, disposition, SPEC and attempt identities.
- Tests for idempotency replay/mismatch, duplicate coordinates, cycle/cell ownership, promotion/freeze, SPEC hash and binding, purpose/SPEC constraints, retry lineage, state edges, cycle close preconditions and concurrent transitions.
- Mutation checks for each guard and ordering boundary.
- No outcomes, confirmation, economic selection, recommendations or Production actions in RS-0.

## 5. Recommended RS-0 defaults to carry with P-B

Unless the Owner disagrees:

- **D4:** no OUTCOME before a SPEC; RS-0 creates no OUTCOME at all.
- **D5:** RS-0 R5 allow-list contains only DISCOVERY_SCAN.
- **D6:** cycle header freezes on the first disposition; R2 is not part of RS-0; cycle closes only after every cell is dispositioned and all attempts are terminal.
- **D7:** defer selection of the first real-data discovery grammar to the mandatory real-data milestone. The first grammar should be a small mechanics/discovery grammar, not a trading hypothesis. This is not permission to read real data now.

## 6. Cross-cutting rules and explicit non-authorization

- Preserve get_observation_territory() as the sole authority for observation territory. Loaded symbols must remain a subset of that territory.
- No guarded-period data; the real-data milestone must use the approved loader path and unguarded periods only after its own reviewed configuration and authorization.
- No V2 readers/workers or other V2 runtime components. Only eligible collectors may be migrated through separately reviewed work.
- No automatic research/validation/Factory/Shadow process may deploy to Production. Human Approval is the only Production gate and approve.py is the only component authorized to approve deployment.
- Factory remains a variant generator and data-sufficiency filter, not an economic selection engine. PF/ROI are informational there.
- Scientific validation, economic evaluation and Production decisions remain separate.
- Synthetic data remains test-only/mechanics-validation data under DL-071. It cannot be presented as operational research evidence or mixed with real results.
- No PostgreSQL schema/DDL, database/Lab execution, loader-root/configuration change, real-data read, registry/broker wiring, guarded data, deployment or Production activity is authorized by this proposal.

## 7. Owner response requested

Please accept or revise:

1. D2 option A, profile rss-json-utf8-v1, with the exact encoding rules in §2.
2. D3-P-A F2/F3 contract direction in §3, including the recommended F2 exact-replay behavior for the one-generation-per-attempt identity.
3. D3-P-B research writer contract in §4 and RS-0 defaults D4–D6 in §5.
4. D7 deferral to the real-data milestone.

If accepted, these decisions will be recorded in the existing DECISION_LOG and the next bounded contract/implementation tasks will be issued. Until then, this document is a proposal only.
