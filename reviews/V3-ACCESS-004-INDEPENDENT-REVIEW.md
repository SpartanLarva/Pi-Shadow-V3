# V3-ACCESS-004 — Independent review

**Review date:** 2026-12-25  
**Reviewed task commit:** `83cb7ca915917f158dc9a0f88de4562ceb21164f`  
**Execution-start base:** `0d52cb3557016998435d99f13b8f1b60f3cd12fd`  
**Review branch:** `review/V3-ACCESS-004-independent-review`  
**Verdict:** **FAIL — REVISION REQUIRED**

## 1. Scope and verification

Independently fetched the task branch and exact commit from GitHub. The branch HEAD is exactly `83cb7ca915917f158dc9a0f88de4562ceb21164f`. GitHub comparison from the declared execution-start base confirms exactly two added files and no existing-file modifications:

- `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_02.md` — 487 lines.
- `handoffs/claude_to_chatgpt/V3-ACCESS-004-REPORT.md` — 88 lines.

The branch is one commit ahead and zero behind the base. `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

Independently inspected the complete Draft 02 and report, and source at the declared execution-start commit, including:

- `data_contract/ledger_v3.py` — exposure record validation/application, global and per-claim exposure indexes, replay, launch validation and Broker-facing helpers;
- `data_contract/ledger_store.py` — flock, refresh, exposure coalescing, write-ahead intent marker, fsync and uncertain-append recovery;
- `data_contract/loader.py` — legacy access-log writer and four guarded loader paths;
- `data_contract/test_ledger_v3.py` — exposure coalescing test;
- the specific direct-reader files listed in Draft 02 §9a.1, including the two download/statistics scripts.

No tests, scripts, simulations, market/guarded data, real registry, host, systemd runtime, filesystem permission inspection, database, Lab, exchange, Production or external retrieval were used. This is a bounded source/document review only.

## 2. Positive findings

1. **Delivery and preservation:** exactly the two expected new files were added. Draft 01, its report, source files and prior evidence were not modified.
2. **R3-01 — correctly corrected:** the draft accurately traces `Ledger.expose` → `uncovered` → `claim_exposed`, identifies claim+interval-only coalescing, and withdraws the false request-evidence claim. Its narrower CS property is supported by source: a successful exposure call means the interval is already represented in the global exposure list before the read; when the call writes new envelopes, the append path fsyncs before returning. A no-op call can only be a no-op because the interval is already covered. The draft correctly says this is contamination/interval accounting, not proof of request identity, resource set or read completion.
3. **Replay qualification:** the statement that replay rebuilds indexes from stored records and does not call `uncovered` is supported by `apply_envelope` / `prepare`; the proposed A mechanism is appropriately left decision-gated because it changes future write/coalescing behaviour and derived indexing.
4. **R3-02 — correctly narrowed:** the unconditional exactly-one claim is withdrawn. The distinction between one in-process write attempt, best-effort delivery, retries as new attempts, and no cross-store atomicity is explicit. The source confirms the legacy `_log` opens in append mode and performs a write without an explicit lock or fsync.
5. **R3-03 — gates properly elevated:** G-1 to G-5 are mandatory pre-cutover gates and remain NOT VERIFIED. The draft correctly says a socket alone is not enforcement and distinguishes source-visible access from actual OS permissions.
6. **R3-04 — appropriately blocked:** the launch writer is NOT FOUND in the tracked source search. The minimum L-1…L-10 constraints are presented as requirements, not as an implemented producer. Broker implementation remains BLOCKED pending a separately reviewed launch-writer design.
7. **Owner authority preserved:** O-4 and O-5 remain OPEN and Owner-reserved. The earlier implication that download statistics could be treated as METADATA has been removed. O-13 and D-A/D-B are also left open; no new record type, persistence store or source-of-truth owner is selected.
8. **No implementation overclaim:** Draft 02 remains PROPOSED — NOT IMPLEMENTED / NOT APPROVED AS AN IMPLEMENTATION. No code, tests, guarded-data reads, host review or cutover is represented as completed.

## 3. Finding requiring revision

### R4-01 — HIGH: direct-read inventory omits two source-visible readers of the guarded roots

Draft 02 §9a.1 and the Channel B report state that no direct reader of `vision_funding` or `vision_premium` was found. The same draft and report identify the two scripts as downloaders/writers, but the source shows that both scripts also read the saved local files after download:

- `protocols/funding_contract.py`: constructs the local file path under `vision_funding`; after optional network download it executes `open(p, 'rb').read()`, opens the ZIP and runs `pd.read_csv(...)` on its contents. It then computes row/timestamp statistics.
- `protocols/prem_contract.py`: constructs the local file path under `vision_premium`; after optional network download it executes `open(p, 'rb').read()`, opens the ZIP and runs `pd.read_csv(...)` on its contents. It then computes row/gap statistics.

These are not merely network writers. They are direct local readers of the guarded roots and must appear in both the direct-reader and writer/acquisition columns (or in a combined reader/writer column). Their classification as O-5 workflows does not make the local read path disappear.

This is material to R3-03: G-1/G-2 concern which processes can read the roots directly. The inventory is the evidence used to identify source-visible bypass paths. The current omission understates the number of source-visible readers and means the bounded inventory is not yet accurate for two of the four roots.

**Required correction:** amend Draft 02 append-only as Draft 03 (do not overwrite Draft 02) and the next Channel B report to list `protocols/funding_contract.py` and `protocols/prem_contract.py` as direct local readers as well as network downloaders/writers. Preserve O-5 as OPEN and Owner-reserved; do not infer an operation or migrate either script. Recheck the bounded inventory against the exact source lines and keep the scope limited to the four roots and the stated caller set.

## 4. Owner-reserved questions — preserve, do not infer

- **O-4:** whether the new Broker path requires a fresh Ledger claim for periods before legacy `GUARD_FROM=2026-08`.
- **O-5:** how the two download workflows are authorized when network acquisition is not one of READ/LIST/METADATA.
- **D-A / D-B:** whether the Owner authorizes a changed exposure coalescing key and/or a request-bound intent/completion evidence role for the existing access log.
- **O-13:** whether one OS-level Ledger writer is required or whether the trusted launch producer and Broker may both write under the existing Ledger locking model.

No answer is inferred here. In particular, correcting the direct-reader inventory does not resolve O-5.

## 5. Disposition and next action

**FAIL — REVISION REQUIRED**, limited to R4-01. The major evidence, audit, enforcement-gate and launch-writer corrections from R3-01 through R3-04 are accepted.

Keep Draft 02 and its report as historical evidence. Prepare an append-only Draft 03 and a new Channel B correction report addressing R4-01 only, with no substantive changes to D-A/D-B, O-4/O-5, O-13, the launch-writer contract or other design decisions.

No code, tests, scripts, real registry/data access, host/Lab/database/runtime activity, external retrieval, Broker implementation or cutover is authorized by this review. After Draft 03, independently review the correction before considering any further task.
