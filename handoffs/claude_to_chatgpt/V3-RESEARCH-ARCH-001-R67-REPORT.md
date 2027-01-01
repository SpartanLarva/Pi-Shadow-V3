# V3-RESEARCH-ARCH-001-R67 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R67 (F2/F3 implementation and V3-only synthetic Lab verification)
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2027-01-01

Reading of the status: every deliverable exists and the F2/F3 work is verified in the V3-only synthetic Lab build, but one acceptance clause is **not met as written**: "the F1–F3 regression passes". The unchanged R63 F1 harness fails one case (Y09) in the canonical run. F1 is byte-identical to the execution base; the failure is a timing-dependent race in F1 itself (see Discovered defects). It is reported, not fixed, because changing F1 is outside this task. Independent review of R67 is **NOT VERIFIED** (pending).

## Interpretation notes

- **Lab database.** The task asks for the Lab check of "cluster/database identity, state, catalog, ACLs and row counts" and forbids deleting, truncating or resetting pre-existing objects. The existing database `pi_shadow_v3_f4_lab` holds six immutable legacy kind-contract rows that cannot be backfilled with the new columns, and the restrictions do not allow changing it. I therefore built a **new database** in the same V3-only cluster by the original build sequence (fixtures A/B/C, F1/F4/F5/F6, helpers), applied the R67 changes there, and recorded the catalog digest and row counts of the old database before and after (identical). The only change visible outside the new databases is two new NOLOGIN roles.
- **Nullable format columns.** The four columns are nullable with an all-or-none CHECK, because legacy five-column kind rows must still be insertable for the unchanged R63 harness (F1 regression). F2 fails closed when the kind row has no pair (`REJECTED_FORMAT_CONTRACT`, harness F2-R-11e). This is my implementation choice under DL-016, not a contract change.
- **Kind-writer result codes** (`REGISTERED`, `REPLAYED`, `REJECTED_KIND_CONTRACT_EXISTS`, `REJECTED_RESTORE_BARRIER`) and its four named 22023 cases are my choice; CONTRACT-7 does not define them. Please check them in the review.
- **F2 on an unexpected F5 result.** CONTRACT-7 §13.2 item 3 does not say what to do when the nested F5 returns something other than `CONFLICT_HOLD` or the barrier result. F2 raises a class-23 error (rolling back the candidate rows). Not exercised (F2-I-01).
- **S-4 no-bypass check.** The harness session user is a superuser, for whom `SET ROLE` is always permitted, so a literal "SET ROLE is refused" test is meaningless there. The no-bypass cases S06a–e use `pg_has_role(..., 'MEMBER'/'USAGE'/'SET')` on the catalog instead, together with S05/S05b (no membership edge at all).
- **CONTRACT-7** is a full copy of CONTRACT-6 with a revision note; only F2-R-11d changes. Its status is **PROPOSED**. CONTRACT-6 is untouched.
- Roles: `rss_publication` (F2, F3) and `rss_kind_registrar` (kind writer) are NOLOGIN with no membership edge and no default ACL. `rss_owner` owns the functions. Administrative powers (superuser, role administration) are reported, not claimed eliminated (CAT-1e).

## Changes made

- **DL-084** (D-1 RFC 8785 JCS as `L2-CANON-1`, D-2 strict profile, D-4 `canonicalization` column, D-3 OHLCV as the first-artifact direction) and **DL-085** (Lab authorization for R67 only). DL-079 and DL-062 are not rewritten.
- **CONTRACT-7** (F2-R-11d corrected: an exact repeat, or a repeat with a differing pair, is decided at F2-6 before the F2-11 pair comparison; F2-6 semantics unchanged).
- **Schema:** `rss.artifact_kind_contract` gains `format_contract_id`, `format_contract_version`, `definition_digest`, `canonicalization` (nullable; all-or-none; 32-octet digest; `canonicalization = 'L2-CANON-1'`); rows stay immutable through the existing guard. One controlled writer: `rss.register_kind_contract` (13 arguments, advisory lock per key, P0 barrier first).
- **F2** `rss.register_generation` and **F3** `rss.finalize_generation` as specified in CONTRACT-6/7 (clause orders, 22023 named cases, slot/attempt/generation lock order, F2-6 replay with current-truth result, DL-074 reference rule, F2-15 sentinel-only rollback boundary, F3 decision tree).
- **S-4 grants:** explicit REVOKE from PUBLIC and `rss_writer` on the three functions, EXECUTE only to `rss_publication` (F2, F3) and `rss_kind_registrar` (kind writer). F1/F4/F5/F6 grant intent unchanged.
- **First L2 file:** `data_contract/l2/ohlcv_bars.l2.json`, its canonical bytes (612 bytes, no trailing newline) and the SHA-256 file. Digest `d445d96e962a2509ef3906e7f7dc799feb1599965b1b7543a8eb4d5eca508626`, reproduced independently with Python, `jq -cS` and Node, and equal to the persisted row (harness K01).
- **Tests:** 30 offline source-level tests in `sql/test_rss_register_finalize_generation.py`; a Lab harness `sql/r67_f1_f3_pg_lab_harness.py` (170 entries) and a fixture `sql/r67_f2_f3_fixture_helpers.sql` (test-only schema `r67t`); a probe `sql/r67_f1_y09_concurrency_probe.py`.
- **State:** `CURRENT_STATE.md` §20EX; `NEXT_ACTIONS.md` updates on items 134 and 139 (statements only; item 139 stays OPEN).
- No F1/F4/F5/F6 source, R18/R20, territory-invariant, Human Approval or `approve.py` change. The optional stale F1 source-header comment correction was not made.

## Changed file paths

Against the execution-base parent `1b2da7e2aacdb9e55578020d086958bd2ad2c564` (task issuance tip) and through commit `34057cbde1a45c97cd4b11c61e390f57a87faf40`:

```
M	CURRENT_STATE.md
M	DECISION_LOG.md
M	NEXT_ACTIONS.md
A	data_contract/l2/ohlcv_bars.l2.canonical.json
A	data_contract/l2/ohlcv_bars.l2.json
A	data_contract/l2/ohlcv_bars.l2.sha256
A	evidence/R67/R67_F1_regression_and_Y09_probe.txt
A	evidence/R67/R67_harness_stdout_transcription.txt
A	evidence/R67/R67_offline_mutation_results.txt
A	evidence/R67/R67_run_record.txt
A	reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-7.md
A	sql/r67_f1_f3_pg_lab_harness.py
A	sql/r67_f1_y09_concurrency_probe.py
A	sql/r67_f2_f3_fixture_helpers.sql
A	sql/r67_publication_roles_grants.sql
A	sql/rss_finalize_generation.sql
A	sql/rss_kind_contract_format_schema.sql
A	sql/rss_register_generation.sql
A	sql/rss_register_kind_contract.sql
A	sql/test_rss_register_finalize_generation.py
A	handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R67-REPORT.md   (this report, separate commit)
```

## Commit SHA

- Substantive work: `0afc57f036a3aff611f093f3c07d0a7059198a9a` (parent `1b2da7e2aacdb9e55578020d086958bd2ad2c564`).
- Harness corrections and probe: `e0a5f7b483073637efa378f5ed2e6783ec883c86`. No SQL function, schema, grant or contract text changed in it.
- Evidence, offline assertions, state documents: `34057cbde1a45c97cd4b11c61e390f57a87faf40`.
- This report is committed separately after those (a report cannot contain its own commit's SHA); its SHA is given in the Owner reply and in the next documentation task. `main` (`3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`) and `development/v3-build` (`53e63f9bfcfd5bea0061885a1238e953abba37ad`) were verified unchanged after each push.

## Tests and their actual results

Offline (run locally, no database):
- `python3 -m pytest -q -p no:cacheprovider sql/test_rss_register_finalize_generation.py` → 30 passed.
- `python3 -m pytest -q -p no:cacheprovider sql` → 141 passed.
- Offline mutation check: 28 of 28 source mutations CAUGHT on the committed tests. The first pass left 4 mutants alive; two tests and extra assertions were added and the mutants re-run (`evidence/R67/R67_offline_mutation_results.txt`). These tests read SQL text only; they do not prove runtime behavior.
- Independent recomputation of the L2 digest: Python (in the test), `jq -cS` + `sha256sum`, Node → same digest.
- Per staged commit: pre-commit hook exit 0, privacy scan 0, `git diff --cached --check` clean, full staged diff read (scratch copy compared with `cmp` immediately before each commit).

Lab, canonical run 2027-01-01 (commit `e0a5f7b…`, database `pi_shadow_v3_r67_a6`, V3-only cluster, Unix socket only, no TCP listener before/after):
- **R67 harness: 170 entries, 168 PASS, 0 FAIL, 2 NOT EXERCISED.** Covers the S-4 catalog/privilege checks, the kind writer (K01–K09), F2 (P0, 22023 cases, refusals, recovery link O-4a–d, replay, DL-074 conflict path, F2-D-03 barrier fault injection, cross-slot payload owner), F3 (P0, refusals, eligibility, decision tree in injected states, concurrency with observed lock waits) and the combined F1→F4→F2→F3 slice (SL01–SL07: F1 then returns `REUSED_FINALIZED`).
- **Unchanged R63 F1 harness: 179 entries, 174 PASS, 1 FAIL (Y09), 1 NOT EXERCISED (IC09), 3 OBSERVED.**
- Y09 probe: 8 repetitions, 4 showed engine error 23505 for a caller (see below).
- NOT EXERCISED, with reasons: **F2-I-01** (class-23 integrity states would need disabled guards or corrupted immutable history); **F3-D-03** (second-FINALIZED 23505 is unreachable by construction: F3 finds the existing FINALIZED generation under the slot lock first; the partial unique index itself is checked in F3-D-03i).
- CONTRACT-7 §15 mapping (checked by extracting the 59 case identifiers of §15 and comparing them with the harness entries): 49 appear literally; the other 10 are group headings covered by lettered entries (F2-A-10 as a–d, F2-R-01 as a/b, F2-R-07 as a/b, F2-R-08 as a–d, F2-R-10 as a–f, F3-R-01 and F3-R-02 as a/b), F2-D-02c (covered by the DL-074 worked example F2-D-02f, which exercises the same two-digest-group rule), F2-D-02e (a method note: the generations are built by plain INSERTs of several attempts, stated in the harness) and F2-X-05 ("cannot occur through F1; not a case"). The only exercised-gap entries are the two NOT EXERCISED ones.
- Not run: anything against V2, real/guarded/market data, Production, any adapter, broker, worker or pipeline; no pre-R67 build probe of the Y09 race.

## Evidence

- `evidence/R67/R67_run_record.txt` (identity, build sequence, source hashes, before/after comparison of the pre-existing database, cluster-level changes, development-iteration disclosure), `R67_harness_stdout_transcription.txt`, `R67_F1_regression_and_Y09_probe.txt`, `R67_offline_mutation_results.txt`.
- Pre-existing database `pi_shadow_v3_f4_lab`: catalog digest (128 lines) SHA-256 `87b7d4458e50bc8fe375ca927fcbd6eb3471816a3d177514c6b572b67b951611` before and after (diff exit 0); row counts identical (diff exit 0).
- Harness SHA-256 `446f8c9364754d445b8922f52e8b7e285b53939a500d92a31192fa10fe146e5b` (file at `e0a5f7b…`); original harness stdout SHA-256 `23a2cf31806c188b649a93f91ed342d87351fc9555bd944b6c4e1938b4f13873`; R63 stdout `a9e63e6ba25ba4a37414aa1d729c22845d4f56139c14b7603c03dc81f46c36d7`; probe stdout `9bb7003cb6b284e1c29c38582b06d6dc696cb11ee9a62e3322c0d3f177f8d47f`. The raw run directory (including the harness result JSON files) stays on the Lab and is not committed.
- F1, F4, F5, F6 sources and the R63 harness: empty `git diff` against `01a1974d938223d75391a6a064154ca5ae5cc801`.
- **Development-iteration disclosure.** Five earlier Lab runs (`pi_shadow_v3_r67_a1` … `a5`, same runner, commit `0afc57f…`) found only TEST-code defects, listed in the run record; runs a2–a5 used an uncommitted overlay copy of the harness, and the corrections were then committed (`e0a5f7b…`). The canonical run used the committed file only. The five databases and their synthetic rows remain in the cluster (not deleted, per the restriction). Two NOLOGIN roles (`rss_publication`, `rss_kind_registrar`) exist cluster-wide from the first run.

## Discovered defects

1. **F1 first-reservation race (Y09): arises in the F1 slot insert; F1 is unchanged by R67; not fixed.** With six simultaneous first callers of one new request, some callers get the engine error **23505** on `artifact_publication_slot_artifact_key_spec_binding_key` instead of `ATTACHED_TO_ACTIVE`. Always exactly one caller is `RESERVED` and exactly one attempt exists, so no duplicate state is created; the defect is an unstructured error to the losing caller. The probe produced it in 4 of 8 repetitions, including with a 1.5 s hold. The two-session cases (R63 Y01–Y08b) pass. F1 is unchanged by R67 and nothing in F2/F3 is on this path. Whether it predates R67 is **NOT PROVEN** (no pre-R67 build was probed), but the F1 source is identical to the execution base. Fix options belong to an F1 task: serialize new-slot creation per request key (an advisory lock like the kind writer's) or handle the unique violation and re-read. **Owner/ChatGPT decision needed** on whether this is an F1 contract defect or an accepted limitation.
2. **R63 harness order dependency.** B01e closes every `restore_barrier` row in the database, so it fails in a database where earlier cases left closed restore operations; the R63 harness must run first in a shared database. Also its first requester helper reads a row created in the same statement (invisible to the statement snapshot), so it needs a prior `r56t.ensure_base()` call in an empty database. Both are test-harness properties, unchanged here.
3. CONTRACT-7 carries no definition for the kind-writer result codes or for the F2 response to an unexpected F5 result (see Interpretation notes).

## Outstanding risks

- The four columns are nullable in this build; a NULL pair is refused by F2 but the schema alone does not force a pair.
- The database checks only the shape and length of `definition_digest` and the canonicalization identifier. That the digest equals SHA-256 of the L2 file's canonical bytes is an **evidence step** (done here by independent recomputation), not an enforced constraint.
- F2-I-01 and F3-D-03 are not exercised; class-23 paths rest on code reading and the offline tests.
- Lab verification is on a synthetic build on one cluster; no production database, adapter or pipeline was touched and none is claimed. O-2 remains BLOCKED and is not a dependency.
- CONTRACT-7 is PROPOSED; the implementation follows it; an independent review may change either.
- Five iteration databases and two cluster roles remain in the Lab V3 cluster.

## Recommended next step

Have ChatGPT review R67 and decide Discovered defect 1 (F1 Y09 race) as a small bounded F1 task, because F1 is the entry point of the slice that now exists end to end (F1→F4→F2→F3 on real PostgreSQL).

### My own ideas and risks for ChatGPT (co-thinker notes)

1. **Enforce the digest inside the database.** Let the kind writer also store the canonical bytes (`bytea`, about 600 bytes for OHLCV) and add a CHECK `sha256(canonical_bytes) = definition_digest`. That turns today's evidence step into an invariant and keeps the DB as the single source of truth for what "format pair X/1.0.0" means. JCS itself still stays outside SQL (the registrar computes it), so no custom canonicalization code is needed in PostgreSQL.
2. **Make the columns NOT NULL in the real schema.** The nullable form exists only because test databases carry legacy fixture rows. A new V3 database with no legacy rows can declare all four NOT NULL from the start, and F2 needs no fail-closed branch for NULL then. Worth deciding before the real DDL is written.
3. **Use existing tools for the next harnesses.** The psql-subprocess Python harness works but is home-grown. pgTAP (assertions) and PostgreSQL's own isolation tester (`pg_isolation_regress` style permutation specs) already solve lock-wait and interleaving tests more precisely than sleep-based threads, and Y09 above is exactly the class of race where permutation specs are stronger. Under DL-077 this is a reuse candidate, not a dependency decision.
4. **Commit a generic Lab runner.** Each task rewrote an uncommitted runner from the same pattern. One small parameterized runner (identity checks, before/after digest, build sequence, cleanup) would remove that repetition; it needs no new state or process.
5. **Thin slice is now real.** F1→F4→F2→F3 runs end to end on real PostgreSQL with a real OHLCV kind contract. The cheapest useful next proof is a concurrency and restart test of the whole slice (kill a session mid-transaction, confirm the next caller recovers) before any adapter exists, because that is where the "RUNNING BUT STALLED" class of problem would show first.
6. **Risk to keep visible:** the kind-writer and F2 behaviors not fixed by CONTRACT-7 (result codes, unexpected-F5 handling) became de-facto contract by being implemented. Please either accept them in the review or send them back, so they do not harden unnoticed.
