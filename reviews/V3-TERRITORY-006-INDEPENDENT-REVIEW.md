# V3-TERRITORY-006 — Independent review

**Disposition: PASS WITH LIMITATIONS**  
**Reviewed source commit:** `1a653f2e7421d71acc69d9d51dbe987ffa000e9f`  
**Parent:** `4a2d01ebd55aed876abcf15db3d6c4e7b55cd92c`  
**Scope:** EXP-0001 common reader, its four callers, central loader/territory authority, synthetic tests, historical-result diff and the bounded loader-hash provenance search.

## 1. Recovery and source verification

Repository: `SpartanLarva/Pi-Shadow-V3`; working ref: `development/v3-build`.

The source commit is a direct child of the stated parent. GitHub compare reports exactly two changed paths in that commit:
- modified `protocols/exp0001_common.py`;
- added `protocols/test_exp0001_common.py`.

No manifest, authority, central-loader, caller or historical `protocols/results/` file is changed by the source commit. The completion report is a separate documentation commit. The branch contains four documentation commits after the source commit; the files reviewed at the branch ref contain the report and the current task/state records.

## 2. Findings — accepted implementation

1. **Symbol membership uses the sole authority.** `symbols()` returns a new sorted list derived from `observation_territory.get_observation_territory()`. No symbol list is copied or hard-coded, and no market-data directory discovery remains in this wrapper.
2. **Market-data reads pass through the central loader.** `load()` calls `data_contract/loader.py`; territory, holdout, hypothesis-registration, hypothesis-file hash, allowed-month and access-log controls remain centralized. The wrapper does not implement a competing membership or holdout authority.
3. **Caller surface is preserved.** The four callers continue to use only `C.MONTHS`, `C.load` and `C.symbols`. The new optional `hypothesis_id` argument is backward-compatible with the existing calls and permits guarded-month access only through the central guard.
4. **Returned frame shape is preserved for non-conflicting data.** The wrapper selects `open_time` plus the nine existing value columns, removes duplicate timestamps, sorts, resets the index, adds `source='vision'`, and returns `None` when the central loader finds no rows.
5. **The tests are appropriately synthetic and focused.** They cover authority-only membership, no disk discovery, wrapper output semantics against the old reader on synthetic data, central access logging, out-of-territory denial before data reads, holdout/registration/hash/allowed-month checks, and conflicting duplicate handling.
6. **Historical evidence is preserved in the reviewed source diff.** The two-path compare confirms that no historical result or evidence artefact was modified or regenerated.

## 3. Limitations and report corrections

### L1 — Conflicting duplicate timestamps change behaviour

For duplicate `open_time` rows with different values, the old reader retained whichever row appeared first before sorting. The new wrapper raises `ValueError` rather than choosing an order that the central loader's unstable sort cannot guarantee. This is a defensible fail-closed choice, but it is a real behaviour change and is not exact semantic equivalence for conflicting duplicates. Whether such conflicts occur in the actual Vision archives remains **NOT VERIFIED** because no raw data was accessed. Keep this limitation explicit; do not broaden this task by changing the central loader.

### L2 — Caller None-handling is overstated in the report

The report says the four callers already handle `None` results. That is not true for every path:
- `exp0001_events.py` returns early when the per-symbol load is `None`, but its `btc()` helper dereferences the BTC load without checking for `None`.
- `exp0001_independent_check.py`'s `px()` helper calls `set_index` on the load result without a `None` check.
- `exp0001_g_selection.py` and `exp0001_power_table.py` do handle missing per-symbol data.

These unchecked reference/event-symbol paths pre-date this change; the wrapper preserves the old `None` contract. They are not a newly introduced regression, but the report must not claim all four callers handle missing data. Their real-data availability is **NOT VERIFIED**.

### L3 — V2 exclusion must be applied to the residual-reader list

The report still says Owner decision #19 is open. This is stale: **DL-020 resolves NEXT_ACTIONS #19**. V2-era feature-store readers and all other V2 downstream/runtime components are excluded from V3; only reviewed/adapted collectors are eligible for migration.

The report also lists `a1_2_measure.py` and `a1_2_loader_equivalence.py` among raw quote readers while separately placing the `a1_2_*` family among V2-era feature-store readers. Under DL-020, those `a1_2_*` paths are excluded from the V3 active-reader backlog and must not be assigned as V3 enforcement work. The report's other named residual paths are not automatically accepted as active V3 readers merely because they appear in its list; their V3 status must be established before prioritization.

### L4 — Provenance search boundary

The reported hash search is bounded to the published repository tree at the stated commit and does not cover Lab, external volumes or unpublished records. The reviewer accepts it only as a repository-bounded search. External references remain **NOT VERIFIED**. The search command/output was not independently re-executed in this review.

### L5 — Tests not independently executed

The report records 57 passing tests. The reviewer inspected the changed test source and its fixtures, but did not independently execute pytest. The 57 total is consistent with the new suite's 19 test cases and the existing territory suite's 38 cases. This review therefore verifies test design and reported output, not a fresh local test run.

## 4. Territory and production status

This change closes the identified EXP-0001 direct-reader bypass only. It does **not** establish complete global-territory enforcement. Other genuine V3 direct readers, if any, remain to be identified and routed through the existing authority/loader. V2 runtime/readers are not part of that backlog under DL-020.

No raw/holdout data, Lab, Production, services, databases or external volumes were accessed. No production action was taken or authorized. Historical results remain unchanged.

## 5. Disposition and next action

**PASS WITH LIMITATIONS.** The source change meets the bounded V3-TERRITORY-006 objective and is accepted as a non-production implementation milestone. L1, L2, L3 and L4 remain explicit limitations; none justifies changing the central loader or weakening the territory invariant.

Next, perform a narrowly scoped, evidence-only inventory of remaining **V3** direct data readers. Apply DL-020 before classifying candidates: do not carry V2 downstream/readers/workers/pipelines into V3, and do not investigate their former Lab/runtime state. If a candidate's V3 lineage cannot be established from current repository evidence without inspecting excluded V2 source, mark it **NOT VERIFIED** and leave it out of the active V3 backlog. No code change is authorized by that inventory task.
