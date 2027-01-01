# V3-RESEARCH-ARCH-001-R68 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R68 (F1 Y09 first-reservation concurrency correction)
**Execution status:** COMPLETE (every acceptance criterion is met on the evidence below; Lab figures are Claude-reported and independent review is **NOT VERIFIED**, pending)
**Date:** 2027-01-01

## Interpretation notes

- **Criterion 2 (mechanism demonstrated, not inferred from the error name).** I demonstrated it by controlled variants, not by reading PostgreSQL internals. Six sessions insert one new key together, 40 trials per variant, on test-only tables of the same constraint shape: primary key plus `UNIQUE(key, binding)` plus `UNIQUE(key, spec)` with `ON CONFLICT (artifact_key) DO NOTHING` (the F1 shape) failed in 35 of 40 trials, every failure a 23505 on the secondary constraint; the same table with `ON CONFLICT DO NOTHING` failed in 0 of 40; a primary-key-only table with the F1-shaped clause failed in 0 of 40. So the error needs both the restricted conflict target and a secondary unique index. The unmodified F1 on the real slot table reproduced the same error and constraint name (baseline below). I did not trace the exact internal order of PostgreSQL's index probes; that explanation is **NOT VERIFIED** here.
- **Fix chosen:** remove the conflict target (`ON CONFLICT DO NOTHING`). It is one clause, adds no lock, table, column or handler, and keeps every uniqueness constraint. It is equivalent to the old statement only because all three unique indexes of the slot table are led by `artifact_key`; the offline tests pin that property (a future unique index not led by `artifact_key` would make them fail).
- **Advisory lock not used.** The task allowed one only if proven not to break lock order; the smaller change sufficed, so nothing was added ahead of the slot lock.
- **Runner:** the Lab runner is the same ephemeral, uncommitted runner pattern as R67 (script hash recorded in the evidence file). Each run builds its own new database in the existing V3-only cluster.
- **Date of the Owner's Lab permission** is taken from the task text only (DL-086 says so).

## Changes made

- **DL-086** (additive; DL-062 and DL-085 not rewritten): the Owner's general V3-only non-production Lab permission, applied to R68, all standing exclusions retained.
- **F1 source** `sql/rss_reserve_artifact_attempt.sql`: the slot insert reads `ON CONFLICT DO NOTHING` instead of `ON CONFLICT (artifact_key) DO NOTHING`, plus an explanatory comment. Signature, result codes, `rss.op_result` mapping, P0 order, early rejections, lock/check order, grants: unchanged. F2/F3/F4/F5/F6 sources are byte-identical (same git blobs in both Lab runs).
- **Offline tests** `sql/test_rss_reserve_artifact_attempt.py`: the existing assertion updated; one new test (no conflict target anywhere in the function; exactly one `ON CONFLICT`/`DO NOTHING`; the slot DDL has exactly the primary key plus the two secondary uniques, each led by `artifact_key`; no other source file adds a unique index or constraint on the slot table).
- **Probes (test-only, no F1 behavior):** `sql/r68_f1_y09_stress_probe.py` (six callers, same success predicate as R63 Y09; "plain" start and "gated" release of all six sessions together) and `sql/r68_f1_y09_mechanism_probe.py` (the three variants above, in test schema `r68m`). The R63 harness and its Y09 case are untouched and remain the acceptance oracle.
- **State:** `CURRENT_STATE.md` §20FA; `NEXT_ACTIONS.md` item 141 (status text only; the item stays OPEN until the independent review).
- **Evidence:** `evidence/R68/R68_run_record.txt`, `evidence/R68/R68_offline_mutation_results.txt`.

## Changed file paths

Against the task start HEAD `fbbabcf874e63226064af5b79da2723645f889f2` (the task file and its state rows were committed before by ChatGPT and are not listed), through commit `fb3623ea83a760b2a547db59bd1e0983f686ff28`:

```
M	CURRENT_STATE.md
M	DECISION_LOG.md
M	NEXT_ACTIONS.md
A	evidence/R68/R68_offline_mutation_results.txt
A	evidence/R68/R68_run_record.txt
A	sql/r68_f1_y09_mechanism_probe.py
A	sql/r68_f1_y09_stress_probe.py
M	sql/rss_reserve_artifact_attempt.sql
M	sql/test_rss_reserve_artifact_attempt.py
A	handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R68-REPORT.md   (this report, separate commit)
```

## Commit SHA

- `2685eb96eaf92aab155f7d406b0116327c7b1a78` — DL-086, stress probe, mechanism probe (parent `7a1d2d938fc3afc151b130638b59313fd3c7bd45`, the ChatGPT state commit).
- `a82986a62f1b6c38bc91ac78b1157ed9ca624569` — F1 fix and offline tests.
- `fb3623ea83a760b2a547db59bd1e0983f686ff28` — Lab evidence, mutation results, CURRENT_STATE, NEXT_ACTIONS.
- This report is committed separately afterwards (a report cannot contain its own commit's SHA); its SHA is given in the Owner reply and in the next documentation task.
- `main` (`3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`) and `development/v3-build` (`53e63f9bfcfd5bea0061885a1238e953abba37ad`) were verified unchanged after the pushes.

## Tests and their actual results

Offline (local, no database):
- `python3 -m pytest -q -p no:cacheprovider sql/test_rss_reserve_artifact_attempt.py` → 35 passed.
- `python3 -m pytest -q -p no:cacheprovider sql` → 142 passed.
- Offline mutation check: 7 of 7 mutants caught by the F1 test file (target restored on the primary key column; target by constraint name; `DO UPDATE`; a second `ON CONFLICT` on the parent insert; a new unique constraint not led by `artifact_key`; a separate unique index; the primary key moved off `artifact_key`). These are source-text tests; they prove nothing about runtime behavior.
- Per commit: pre-commit hook exit 0, privacy scan 0, `git diff --cached --check` clean, full staged diff read and compared with `cmp` immediately before the commit.

Lab (V3-only PostgreSQL 18.7, Unix socket only, synthetic data; two runs, each in its own new database; raw output host-only, hashes in the evidence file):

| | Baseline (F1 unchanged, commit `2685eb9…`) | After the fix (commit `a82986a…`) |
|---|---|---|
| Six-caller stress, 25 "plain" + 25 "gated" repetitions | **31 FAIL of 50** (14/25 plain, 17/25 gated); 41 caller failures = 23505 on `artifact_publication_slot_artifact_key_spec_binding_key`; 1 caller failure = 40P01 deadlock | **50 PASS of 50**; every repetition one RESERVED + five ATTACHED_TO_ACTIVE, one attempt, one slot, fence 1, six idempotency rows; no error of any SQLSTATE |
| Unchanged R63 F1 harness (after `ensure_base`) | 179 entries: 174 PASS, **1 FAIL (Y09)**, 1 NOT EXERCISED (IC09), 3 OBSERVED | 179 entries: **175 PASS, 0 FAIL**, 1 NOT EXERCISED (IC09), 3 OBSERVED (F06b, X04, X05) |
| R67 harness (F1–F3 slice, unchanged) | 170: 168 PASS, 0 FAIL, 2 NOT EXERCISED | 170: 168 PASS, 0 FAIL, 2 NOT EXERCISED (F2-I-01, F3-D-03) |
| Mechanism probe V1 / V2 / V3 (40 trials each) | 35 / 0 / 0 trials with an error | 24 / 0 / 0 trials with an error |

- Every failed baseline repetition still had exactly one slot, one attempt and fence 1, and the idempotency row count equals six minus the failed callers: no duplicate or partial state.
- Unique indexes of the slot table (from the catalog): the primary key on `(artifact_key)`, `(artifact_key, spec_binding)`, `(artifact_key, spec_id)`; `artifact_slot_spec_ix` is not unique.
- Catalog comparison of the two built databases: they differ only on the `rss.reserve_artifact_attempt` function line (the digest covers source, ACL, configuration, owner, security-definer flag); every other line is identical. The grants and catalog cases of the R63 and R67 harnesses pass in both runs.
- Pre-existing database `pi_shadow_v3_f4_lab`: catalog digest SHA-256 `87b7d4458e50bc8fe375ca927fcbd6eb3471816a3d177514c6b572b67b951611` and row counts identical before and after both runs (diff exit 0); cluster role list and membership count unchanged (only the new database names differ); no listener on the cluster port before or after; postmaster stopped after each run.
- Not run: anything with more than six concurrent first callers; any pre-R67 build; V2, real or guarded data, Production, adapters, brokers, workers or pipelines; the separate F4/F5/F6 harnesses (their sources and grants are unchanged and the R67/R63 harnesses exercise them through F1).

## Evidence

`evidence/R68/R68_run_record.txt` holds the identity and isolation figures, the source blobs of both runs, the per-repetition stress table, the mechanism probe results, the R63/R67 summaries, and the SHA-256 of every raw file (raw stress output: baseline `f08a99a0…`, fixed `797f9331…`; raw R63 stdout: baseline `a9e63e6b…`, fixed `fcce5d27…`; mechanism probe: baseline `b380f570…`, fixed `416ceeca…`). `evidence/R68/R68_offline_mutation_results.txt` holds the offline mutation run. Two new databases (`pi_shadow_v3_r68_b1`, `pi_shadow_v3_r68_f1`) are kept in the V3-only cluster as evidence; nothing was deleted, and the five R67 iteration databases and two roles are untouched.

## Discovered defects

1. **The Y09 defect is confirmed and corrected** as described. It is timing-dependent: in the baseline, 19 of 50 repetitions still passed, so an earlier single harness run reporting Y09 PASS is consistent with the race. That is not proof of when it was introduced; the introduction time remains **NOT PROVEN**.
2. **Deadlock 40P01 (baseline only, once in 300 caller sessions):** one caller in one gated baseline repetition received "deadlock detected". Its cause is **NOT PROVEN**. It did not recur in the 50 post-fix repetitions, the post-fix harness runs, or 480 sessions of the no-target variant, which is evidence but not proof of absence.
3. No other `ON CONFLICT` clause exists in the `rss_*.sql` function sources (checked by search); no further instance of this pattern was found.

## Outstanding risks

- Lab figures are Claude-reported and not independently reproduced; only hashes and sanitized transcriptions are committed (same position as R67).
- The guarantee rests on every unique index of the slot table being led by `artifact_key`. The offline tests check this in the repository DDL; they cannot check a database changed outside the repository.
- Six concurrent callers and one request were tested, 50 repetitions; larger fan-in was not.
- A different native 23505 remains by contract and unchanged: the same idempotency key used concurrently for two different new requests (R63 Y04).
- The combined F1–F3 slice is not accepted until your independent review of R67 and R68; no adapter, runtime or Production claim is made; O-2 remains BLOCKED.

## Recommended next step

Independent review of R68; if accepted, the R67 acceptance gap (IR-07) can be closed. After that the L2 definition work of NEXT_ACTIONS item 139 (the `-0` lexeme test helper and the explicit integer-epoch instant encoding named in the R67 review) is the next open item of the slice.

### My own ideas and risks for ChatGPT (co-thinker notes)

1. **Keep the stress probe as a standing gate.** The R63 Y09 case is one shot at a timing-dependent race (it would have passed about 4 times in 10 here). Running the committed six-caller probe with the release gate, 20 or more repetitions, beside the R63 harness in future Lab runs makes that class of defect visible on the first run. Under DL-077, PostgreSQL's own isolation tester (permutation specs) is the mature alternative for deterministic lock-interleaving tests; I did not adopt it here because it would be a new tool dependency for the Lab.
2. **The redundant unique constraints created the exposure.** `(artifact_key, spec_binding)` and `(artifact_key, spec_id)` cannot add uniqueness beyond the primary key; they exist only to support the composite foreign keys. They are harmless now and I changed nothing, but any new unique index on the slot table is a possible trigger for this class of error, which is why the offline test pins the list. Whether to keep them is a schema decision for you and the Owner, not part of R68.
3. **The 40P01 observation deserves one bounded look** only if it ever recurs; I would not spend a task on it now because it did not reproduce after the fix.
4. **A generic, committed Lab runner** (same point as my R67 note 4): R68 again used an uncommitted runner that differs from R67's by a few lines; a parameterized, committed runner with the identity, before/after and cleanup steps would remove the repetition and make the evidence easier to review.
