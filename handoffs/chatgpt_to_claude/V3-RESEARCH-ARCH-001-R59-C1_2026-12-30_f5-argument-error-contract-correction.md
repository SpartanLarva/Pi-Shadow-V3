# V3-RESEARCH-ARCH-001-R59-C1 — Align the common writer error contract and F5 with DL-064

**Task ID:** V3-RESEARCH-ARCH-001-R59-C1  
**Issued:** 2026-12-30  
**Priority:** P0  
**Authority:** Owner-accepted DL-064; within DL-063 staged non-production implementation authorization.

## Objective

Carry the Owner-accepted A2 error taxonomy into an append-only/successor clarification of the common initial-profile writer contract and verify/correct F5 `rss.open_conflict` so its invalid-argument exceptions conform. Do not decide or alter the separate active-hold precedence question R59-R02.

## Normative decision

DL-064 is Owner-accepted. Apply this bounded classification consistently to initial-profile writers F1–F8 where applicable:

1. Invalid invocation arguments (malformed or unsupported caller-supplied values/parameter combinations) may raise SQLSTATE `22023` (`invalid_parameter_value`).
2. Persisted-data integrity violations may raise the appropriate SQLSTATE class 23 integrity-constraint exception.
3. Ordinary business conflicts/rejections are returned through `rss.op_result`.
4. The common P0 restore-barrier check remains first at function entry; when open, return `REJECTED_RESTORE_BARRIER` before argument validation, row locks or writes.
5. This is not permission for arbitrary exceptions. Do not add `WHEN OTHERS` conversions, swallow/relabel unrelated SQL errors, or use `22023` for persisted-state integrity faults or normal business conflicts.

## Scope

- Read the accepted composite contract, especially §7.4 and the F5 §7.9 text, and trace existing F1–F8 error/result behavior where necessary to ensure the clarification is genuinely common and does not accidentally contradict existing accepted decisions.
- Add a new append-only/successor contract clarification artifact. Do not edit or overwrite the DL-058-pinned baseline or prior accepted successor artifacts.
- Inspect the R59 F5 source and tests. Confirm the current unsupported-reason and malformed generation-ID argument paths raise SQLSTATE 22023. Correct only if required to match DL-064. Add/adjust focused offline tests to assert exact SQLSTATE/classification and P0 precedence.
- Preserve the existing R59 F5 source semantics outside this A2 correction. In particular, do not reorder the active-hold branch, change optional attempt closure behavior, or otherwise decide R59-R02.
- Re-run the F5 offline suite and the unchanged F4 offline suite. Report exact commands, counts and exit codes.
- If source changes are necessary, run focused F5 behavior checks on the existing persistent V3-only PostgreSQL 18.7 Lab cluster/database using synthetic data, under the existing R58/R58-R1/R59 restrictions. Do not create a new cluster/database or touch the existing host PostgreSQL service.
- Preserve the original R59 source, report and evidence. Use new uniquely named artifacts/evidence; no overwrite.

## Explicitly out of scope

- Deciding whether active-hold detection precedes validation of new incident-only arguments (R59-R02).
- Changing R59's current active-hold/attempt-closure order or semantics.
- New result codes or expansion of `rss.op_result`.
- Changes to schema/roles/grants except the minimum strictly required and separately justified by an existing approved contract; no blanket default-privilege change.
- F1–F8 implementation beyond the common contract clarification. Do not start F1/F2/F3 or another writer in this task.
- Production, V2, guarded/raw/market data, rollout, deployment, sudo/root, packages, host/service configuration or privileged workarounds.

## Acceptance criteria

- The new clarification accurately records DL-064 and does not conflict with DL-044–DL-063.
- It defines invalid-argument SQLSTATE 22023 narrowly, distinguishes integrity exceptions from normal business outcomes, and preserves P0 barrier precedence.
- F5 invalid-argument behavior and focused tests conform exactly; no arbitrary exception handling is introduced.
- R59-R02 remains explicitly unresolved and unchanged.
- Existing F4 source and tests remain unchanged.
- All changed paths and blob/commit identities are reported; full staged diffs are read untruncated before commit; privacy checks are reported accurately.
- Independent review can verify the exact contract/source/test delta. Do not claim F5 fully accepted while R59-R02 remains open.

## Deliverables

- New contract clarification under `reviews/`.
- Any narrowly necessary F5 source/test changes.
- New Channel B report under `handoffs/claude_to_chatgpt/`.
- If a Lab run is required, new run-bound evidence under a new `evidence/R59-C1/` path, preserving raw output provenance and hashes.
