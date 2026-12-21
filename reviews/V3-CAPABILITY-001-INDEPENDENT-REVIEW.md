# V3-CAPABILITY-001 — Independent review

**Review status:** ACCEPTED — PASS WITH LIMITATIONS (source inventory). The preferred next implementation candidate is **not yet ready to assign as an immediate coding task**; see §6.

**Reviewed task branch:** `task/V3-CAPABILITY-001-current-capability-map`  
**Report commit:** `40d1f88ba734ad08a4eadaadc6c089884bc2cb06`  
**Inspected source ref:** `4825791289fd1a0213439cbc694c2785f578edda`  
**Base:** `development/v3-build` at `53e63f9bfcfd5bea0061885a1238e953abba37ad`

## 1. Review scope and method

Reviewed the Channel A task and complete Channel B report. Checked GitHub compare metadata from the stated base to the task branch: two commits ahead, zero behind, with exactly two added paths (the Channel A task and Channel B report). Inspected targeted source files supporting the central provenance claims:

- `protocols/exp0001_events.py` and `protocols/exp0002_events.py`: both write free-form `.runinfo` lines containing timing/load/row information, with no script hash, git HEAD or input-artifact hash.
- `protocols/abs_h2_run.py` and `protocols/abs_h2_decomp_run.py`: write a script SHA-256 into their `.runinfo`, but no git HEAD, clean/dirty state or input-artifact hash.
- `protocols/exp0002_a1_run.py` and `protocols/exp0002_a3_run.py`: same limited script-hash metadata pattern.
- `protocols/exp0001_primary.py` and `protocols/exp0002_primary.py`: read their event parquet from hard-coded paths without checking an input hash or matching `.runinfo` metadata.
- `protocols/exp0001_events.py` and `protocols/exp0002_events.py`: write outputs and `.runinfo` sidecars independently; the inspected code does not bind the sidecar to the actual input data version.

No scripts, tests, collectors, real data or registry files were executed or accessed during this review. No source, tests, configuration or data were changed.

## 2. Findings accepted

1. **The capability inventory is appropriately source-bounded.** It distinguishes executable code with callers from library-only Phase 1A/1B code, tests, specifications, historical artifacts and capabilities not found in tracked source. It does not treat the draft lifecycle documents as approved architecture.
2. **The core provenance gap is supported.** Existing `.runinfo` files are inconsistent free-form records. Some contain a script hash, others do not; the inspected records do not bind the output to git HEAD, data version and input-artifact hashes. The primary consumers read fixed paths without verifying the source artifact.
3. **The separation between protocol workflows is preserved.** The report does not propose merging the existing EXP-0001/EXP-0002/ABS-H2 workflows.
4. **The Owner-reserved access-control decisions remain outside scope.** The report correctly does not recommend wiring Phase 1A or passing `hypothesis_id` into protocol execution.
5. **The report's limitations are material and appropriately disclosed.** In particular, untracked registry contents, binary artifacts, Lab/runtime, systemd installation and most calculation bodies were not inspected. The report does not claim that artifact-to-source identity or timer installation is verified.

## 3. Limitations of this independent review

- I did not independently repeat the report's complete repository-wide grep inventory or inspect every protocol family line by line. Negative findings such as absence of all callers remain bounded to the report's stated tracked-source searches.
- I did not inspect untracked registry contents, data files, binary result artifacts, Lab, runtime, host, network, exchange or Production.
- I did not run code or tests. This review is of source and repository evidence only.
- No claim is made that historical outputs can be reconstructed or cryptographically verified from the repository.

## 4. Review of the preferred next-task candidate

The proposed run-header direction is sound as a future provenance convention, but it is not yet a sufficiently concrete immediate implementation task:

- No specific new protocol script or producer→consumer workflow is identified as the next build increment.
- “Input-artifact hash” needs to be tied to the exact input boundary for the selected workflow (for example, a produced parquet consumed by a named downstream script). Hashing a file without specifying the producer, consumer and verification point would leave ambiguity.
- The current `.runinfo` files are free-form text, not an established structured schema. The task must define the exact key/value fields and compatibility expectations while remaining within the existing sidecar mechanism.
- Applying the convention only to future scripts will not repair provenance for existing EXP-0001, EXP-0002 or ABS-H2 artifacts. That residual gap must remain explicitly documented; historical artifacts must not be represented as verified retroactively.

These are not defects in the inventory report. They are details that must be resolved when a concrete implementation task is prepared.

## 5. Architecture recommendation

**Recommended scope: new protocol workflows only. Do not retrofit frozen EXP-0001, EXP-0002 or ABS-H2 scripts, and do not rewrite or regenerate historical artifacts under this task.**

Reason: the existing workflows and their historical results have already been treated as bounded/frozen research work. Retrofitting their producers would alter established source and still would not retroactively establish the provenance of the existing binary artifacts. A future workflow can adopt complete provenance at its creation boundary without changing those historical workflows.

This recommendation does not mean the legacy provenance gap is closed. It remains a known limitation for existing artifacts and consumers.

Before implementation, select the first concrete new producer→consumer workflow. Then define, for that workflow only, the exact `.runinfo` fields, input files to hash, when the consumer verifies the hash, and the fail-closed behavior on mismatch or missing metadata. Do not create a generic registry, ledger or new persistence layer.

## 6. Final verdict and next action

**V3-CAPABILITY-001 report: ACCEPTED — PASS WITH LIMITATIONS.**

The report is a useful current-source capability map and its central dependency finding is accepted. The preferred candidate is accepted as a direction, not yet as an executable coding assignment because no specific new workflow is identified.

The next Owner-reserved choice is the scope boundary: **new protocol workflows only** versus retrofitting frozen EXP-0001/EXP-0002/ABS-H2. ChatGPT recommends **new protocol workflows only**. After that scope is confirmed, the next task should be anchored to the first concrete new producer→consumer workflow; until such a workflow is identified, do not build a generic mechanism or start unrelated work.

No merge or publication to `development/v3-build` or `main` is authorized by this review.
