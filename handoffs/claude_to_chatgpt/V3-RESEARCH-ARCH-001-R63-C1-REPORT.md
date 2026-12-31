# V3-RESEARCH-ARCH-001-R63-C1 — Completion report (F1 correction to DL-070)

**Task ID:** V3-RESEARCH-ARCH-001-R63-C1
**Execution status:** COMPLETE WITH DEVIATIONS (one interpretation of an ambiguous ordering, see Interpretation notes; no acceptance criterion is unmet; F1 acceptance still requires independent review)
**Date:** 2026-12-31

## Interpretation notes and deviations

1. **Start HEAD:** the remote task-branch tip at execution start was `382b10291433b8a9e4d1d373fa67ec52294abded`, equal to the HEAD stated in the Owner message. Start blobs: `sql/rss_reserve_artifact_attempt.sql` `aa3d2e9329062dd947c331a1c1e5dee01aa414a0`, `sql/test_rss_reserve_artifact_attempt.py` `59de1a0e8eac1bb2731ee24d3c02278d311ce686`, `sql/r63_f1_pg_lab_harness.py` `87c582ad71c4afba78d467877b7f1d1ea511ab66`.
2. **Where the parent validation sits (interpretation).** The task says the validation comes "only after" P0 and "before any persistent write or slot lock", and item 2 lists "preserve P0 and the current key/kind/requester/SPEC checks" before "validate the parent JSON shape". I placed the validation (new step 4b) **after** P0 and the existing early business rejections (steps 2-4) and before any write or lock. Consequence, verified on the Lab (V11, V12): barrier open + malformed parents returns `REJECTED_RESTORE_BARRIER`; a key/kind/requester/SPEC defect together with malformed parents returns the business rejection, not 22023. If the Owner wants the malformed-argument check to precede steps 2-4, that is a one-line move; it was not done because DL-070 does not require it and it would change existing precedence.
3. **Named 22023 cases** are carried in the message text as `P_PARENTS_NULL`, `P_PARENTS_NOT_ARRAY`, `P_PARENTS_ELEMENT_NOT_OBJECT`, `P_PARENTS_ELEMENT_FIELD_SET`, `P_PARENTS_FIELD_NOT_TEXT`, `P_PARENTS_ROLE_INVALID`, `P_PARENTS_KEY_NOT_HEX64`, `P_PARENTS_DIGEST_NOT_HEX64`. "Invalid role text" is defined as a value that is not a valid `rss.opaque_ref` (the same regular expression as the domain, asserted equal to the fixture domain by an offline test). The case names are an implementation choice; DL-070 requires only that each case is named and raises 22023.
4. **Outside DL-070 and unchanged:** a NULL or domain-invalid idempotency key still fails natively (observed SQLSTATE 23502 and 23514, X04/X05); a duplicate parent or a self-parent is still a class-23 persisted-integrity error. Not claimed as contract.
5. Report name `-C1-REPORT.md` is new; no earlier handoff file was edited. The R63 harness file was corrected in place (an allowed deliverable); R56/R59/R62 harnesses, F4/F5/F6 and their tests were not touched (blobs verified on the Lab host and locally).

## Changes made

- `rss.reserve_artifact_attempt` only: (a) explicit validation of `p_parents` raising named SQLSTATE 22023 cases, after P0 and the early rejections and before any write or lock; the native-error leak (`jsonb_array_length` on NULL / non-array, `decode` on malformed hex) is gone because every shape check runs before them; (b) for a NEW artifact key, after parent finalization checks and before the slot insert, a read-only lookup of the `ARTIFACT_RESERVE` idempotency key; a row with different request bytes returns `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` (result_code only) with no slot, parent, attempt, transition, idempotency, incident or event row created; (c) header comments updated. Signature, domains, schema, grants, result shape and every other branch unchanged.
- Offline tests: 8 new tests and adapted assertions (see below). Lab harness: new named-22023 matrix, new idempotency cases, concurrent-race check, PA05 expectation changed to the DL-070 behavior.

## Changed file paths

- `sql/rss_reserve_artifact_attempt.sql`, `sql/test_rss_reserve_artifact_attempt.py`, `sql/r63_f1_pg_lab_harness.py` (commit `204ec50520891c884c923d0659327e0baa542996`, parent `382b10291433b8a9e4d1d373fa67ec52294abded`)
- `evidence/R63-C1/R63-C1_run_record.txt`, `evidence/R63-C1/R63-C1_harness_stdout_transcription.txt`, `evidence/R63-C1/R63-C1_offline_mutation_results.txt`, `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R63-C1-REPORT.md` (evidence/report commit; its SHA is given in the Owner message, a report cannot contain its own commit SHA)

End blobs of the three source files: `364c4c51768a1093b0d4489172a0c6277e64e022` (SQL), `be780a086e1096c24840eecf513ca9047d431422` (tests), `f56d288d1d3a9ac2a668658c96a3edc4b7e0063f` (harness); the same blobs were measured on the Lab host.

## Tests and their actual results

Offline command (same as R63, with the F1 file added): `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py sql/test_rss_release_conflict_hold.py sql/test_rss_reserve_artifact_attempt.py`
- Pre-correction, start HEAD: **103 passed** (77 + 26 F1 tests).
- After the correction: **111 passed** (77 + 34 F1 tests). The task's "baseline 103 including 26 F1 tests" matches the measurement.
- Three previous assertions had to change because they encoded the pre-DL-070 behavior: "no RAISE / no 22023 in the source", "NULL `p_parents` rejected natively" and the PUBLIC/ROLE token scan (the new case names contain the word ROLE); the step-9 position helper now selects the last idempotency lookup. A pre-existing weak assertion (a position token that also matches the parent check) was left as is; the replay segment test now uses a precise token.
- Mutation checks (temporary copies of the F1 source, uncommitted script; output in `evidence/R63-C1/R63-C1_offline_mutation_results.txt`): **29 mutations, 29 caught**: P0 moved after the digest check; each of the eight named validation cases removed; role regex loosened; key regex made case-insensitive; digest regex shortened to 32; missing-field and extra-field allowance; unnamed 22023 message; wrong SQLSTATE; validation moved after the slot insert; array length taken before validation; nonexistent parent raising 22023; new-key idempotency lookup removed; lookup moved after the slot insert; wrong result code on mismatch; comparison by key instead of request bytes; generic exception handler; detail code populated; refusal returning an incident id; hold refusal after idempotency; a second barrier check; replay dropping the finalized generation id.
- Limits of the offline suite: static source checks only; nothing is executed.
- Lab harness (existing persistent V3-only PostgreSQL 18.7 cluster and database, synthetic data): **179 entries, 175 PASS, 0 FAIL, 1 NOT EXERCISED (IC09, unreachable without a SHA-256 collision), 3 OBSERVED** (F06b replay code after finalization; X04 NULL idempotency key SQLSTATE 23502; X05 domain-invalid idempotency key SQLSTATE 23514). Exit code 0, stderr empty. Previous R63 run: 115 entries, 106 PASS.

## Evidence

`evidence/R63-C1/`. The run record is a transcription of the host captures (not verbatim) and lists the SHA-256 of every raw capture; raw captures stay on the host. The harness transcription carries ids and statuses only because the harness truncates its detail text on stdout; the full notes are in the raw results JSON on the host (hash in the record). Verified on the host before any write: cluster not running, data directory not a symlink, fetched HEAD equal to the expected commit, F1 present with owner `rss_owner`, SECURITY DEFINER, `search_path=pg_catalog, rss;rss.writer_ctx=controlled`, ACL `{rss_owner=X/rss_owner,rss_writer=X/rss_owner}`. Only F1 was replaced (CREATE OR REPLACE as `rss_owner`; no grant or revoke). Catalog digest before/after differs in exactly one line (the F1 function line); F1 properties and ACL identical before and after; row counts equal right after the install; afterwards the harness added synthetic rows only (no count decreased). The cluster was stopped again (postmaster gone, pid file absent); TCP listeners 0 before and after. No cleanup, DELETE, TRUNCATE, reset, sudo, package, systemd or host-configuration action; the existing R62 contradictory synthetic fixture was not touched.

## Traceability

| Requirement | Where verified |
|---|---|
| DL-070 `p_parents` array shape, exactly three text fields, 64 lowercase hex, 22023 named cases, after P0 and before writes | source step 4b; offline `test_c1_*`, mutations; Lab V01-V10 (SQLSTATE 22023 read from the server, case name in the message, state unchanged) |
| Valid but non-finalized parent stays `REJECTED_PARENT_NOT_FINALIZED` | offline `test_c1_a_nonexistent_parent...`; Lab V09b, I05f, PA01-PA04 |
| Sequential idempotency mismatch on a new key leaves no slot / parent rows | source step 5 lookup; offline order tests; Lab I05, I05b (zero delta in all tracked tables), I05c (with a finalized parent) |
| Existing-slot identity conflict via F5 and active-hold precedence unchanged | Lab IC01-IC08, H01-H04, I05d, I05e, Y05b, Y08b |
| Concurrent same-key race stays class 23 and rolls back | Lab Y04a-Y04c (SQLSTATE 23505; no slot, parent or attempt of the loser visible) |
| Result codes and fields exactly as DL-070; `detail_code` NULL | offline `test_c1_result_population_is_exactly_dl070`, `test_exact_result_code_set...`; Lab `result_is` checks on every case |
| DL-063 P0 first, no second check | offline barrier tests and second-barrier mutation; Lab B01a-B01e, V11a/V11b |
| DL-064/DL-066 named invocation-only 22023, no generic conversion | offline no-handler assertions and mutation; Lab V* matrix |
| DL-065/067/068 F5 integration and hold rules preserved | F5 call and its arguments unchanged (offline); Lab IC*, H*, Y05, Y06, Y08 |
| DL-040 requester/SPEC rules; DL-044 no replacement/takeover | unchanged code; Lab SP01-SP11, N07-N09, L01-L05 |
| F4/F5/F6 and grants unchanged | blobs equal pinned values (offline test, host measurement); ACL and digest diff on the host |

## Discovered defects

None new in F4/F5/F6. Existing weak assertion noted above (offline test position token), not corrected beyond the replay segment.

## Outstanding risks

- The ordering interpretation in note 2 is reviewable.
- Offline tests are static; behavior rests on the Lab harness (synthetic data, one PostgreSQL 18.7 instance, no power-loss or other-version claim).
- IC09 not exercised; X04/X05 outside the contract.
- Raw captures and the runner script are not in the repository.
- F1 remains NOT ACCEPTED until independent review; F2/F3 not started.

## Recommended next step

Independent review of F1 against DL-070 (this report, the three source blobs and `evidence/R63-C1/`). Owner may confirm or change note 2.
