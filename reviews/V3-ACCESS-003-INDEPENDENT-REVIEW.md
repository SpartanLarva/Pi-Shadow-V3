# V3-ACCESS-003 — Independent review

**Review date:** 2026-12-25  
**Reviewed task commit:** `1aa7490e34251f1326a8eb801f0024da04b4bee5`  
**Execution-start base:** `bf0e9f68d7f647bee867283e8acb1f8b61cd6c97`  
**Review branch:** `review/V3-ACCESS-003-independent-review`  
**Verdict:** **FAIL — REVISION REQUIRED**

## 1. Scope and verification

Independently fetched the task branch and exact commit from GitHub. The branch HEAD is exactly `1aa7490e34251f1326a8eb801f0024da04b4bee5`. GitHub comparison from the declared execution-start base confirms exactly two added files and no existing-file modifications:

- `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_01.md` — 337 lines.
- `handoffs/claude_to_chatgpt/V3-ACCESS-003-REPORT.md` — 87 lines.

The branch is one commit ahead and zero behind the base. `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

Independently inspected the complete Draft 01 and report, and source at the declared execution-start commit, including:

- `data_contract/loader.py`
- `data_contract/ledger_v3.py`
- `data_contract/ledger_store.py`
- `data_contract/observation_territory.py`
- `data_contract/registry_contract.py`
- `data_contract/test_ledger_v3.py`
- `protocols/funding_contract.py`
- `protocols/prem_contract.py`
- `protocols/exec1.py`, `exec2.py`, and `exec1_report.py`
- DL-043 and the relevant access decision context.

No tests, scripts, simulations, market/guarded data, real registry, host, systemd runtime, filesystem, database, Lab, exchange, Production or external retrieval were used. This is a bounded source/document review only.

## 2. Positive findings

1. **Scope and append-only delivery:** the exact two-file deliverable scope is met. Historical records and source files were not changed.
2. **DL-043 fidelity:** the draft correctly treats Ledger v3 as the new-path authority, the Broker as the OS-backed identity boundary, legacy records as historical rather than new-path permission, and the quote manual lock as still in force. It does not claim implementation or authorize guarded reads.
3. **Purpose/replay separation:** the proposed exact-purpose check at the Broker-facing `resolve_claim` boundary, rather than inside `_access`, is a sound way to avoid invalidating historical exposure replay, whose record schema has no purpose field. The grant's purpose is fixed at registration.
4. **Null-symbol handling:** rejecting `symbol=None` on the new Broker-facing path while leaving historical replay semantics unchanged is appropriately fail-closed. Requiring an explicit canonical symbol set and validating the entire set against `get_observation_territory()` preserves DL-018.
5. **Claim selection:** requiring exactly one claim to authorize the entire request, with zero and multiple matches denied, is deterministic and avoids client-selected claim IDs or silent first-match behavior.
6. **Trust-chain honesty:** the OS, pidfd, cgroup and systemd properties are labelled ASSUMPTION / NOT VERIFIED. The draft correctly distinguishes unit-instance identity from binary identity and identifies the launch-record writer as NOT FOUND.
7. **Caller findings:** the report correctly identifies that the two real `check_*` callers download network files and then inspect file contents; it does not force the download into READ/LIST/METADATA. O-5 is appropriately left open. `check_quotes_days` has no non-test caller in the bounded search and is not assigned invented caller semantics.

## 3. Findings requiring revision

### R3-01 — CRITICAL: exposure coalescing does not preserve per-request or per-symbol evidence

Draft §§4.5 and 8 claim that the Broker records exposure before reading, and that the Ledger exposure is the surviving durable evidence if the Broker dies between data access and audit. The same draft's O-10 acknowledges that the current exposure index is interval-only.

The source confirms the gap:

- `ledger_v3.uncovered(st, claim_id, start, end)` obtains gaps using only `st.claim_exposed[claim_id]`.
- `ledger_store.Ledger.expose()` validates the supplied exposure record, then writes only uncovered intervals for that claim.
- It does not include `source`, `op` or `symbol` in the coalescing key.

Draft §4.5 calls `Ledger.expose` once per symbol. For the same claim and interval, the first call can append an exposure record; subsequent symbols (and later requests for a different source/op/symbol on an already exposed interval) can return no new envelope. Their source/symbol/op is therefore not represented in the surviving Ledger evidence.

This is especially material because the draft writes the audit record only after the data read. If the Broker exits after reading but before the audit append, the surviving exposure may be absent for that request or may describe a different earlier symbol/source/op. It cannot establish what the failed request actually accessed. The statement that the Ledger exposure is the surviving evidence is therefore too strong.

**Required correction:** distinguish authorization validation from durable evidence of the actual request. Specify a crash-consistent, request-bound evidence sequence before any data access. It must preserve at least a unique request identity and the complete source/op/symbol-set/interval/purpose binding, or explicitly state which evidence guarantee is not provided. If this requires changing exposure coalescing, record semantics, or the audit contract, identify the exact change and its governance implications; do not silently change existing lineage. Do not claim that one interval-level exposure proves the request's resource set.

### R3-02 — HIGH: “exactly one audit record per request” is not established

Draft §§3.3 and 8 promise exactly one audit record per request. The described design has separate Ledger and `access_log.jsonl` writes, with the audit written after the data read. No request id/idempotency rule, atomic relationship, crash recovery rule, or durable append guarantee is specified. A process crash, host failure, or audit write failure can leave zero audit records after a data read; a retry can also create a second record for the same logical request.

The outer exception handler can provide one audit attempt for handled in-process failures, but it cannot guarantee exactly-once evidence across process failure or retry.

**Required correction:** narrow the claim to the guarantee actually specified, or define a request-id-bound, crash/retry-safe audit protocol using the existing evidence mechanisms. Explain ordering, fsync/durability assumptions, duplicate/retry handling, and partial outcomes. Do not introduce a new persistence store or claim transactional exactly-once semantics across independent Ledger and audit-file writes without a mechanism.

### R3-03 — HIGH: exclusive Broker read permissions are a hard enforcement precondition, not merely an operational note

Draft §2 says the Broker is the only process with read permission to the data roots, while O-11 correctly says this is NOT VERIFIED. Without exclusive OS-level read permissions, the client can bypass the Broker and read the files directly; the Broker then cannot be the sole enforcement boundary.

**Required clarification:** elevate exclusive data-root permissions, non-delegated cgroup control and service-UID isolation to explicit pre-cutover security gates. State that no Broker cutover is possible until those properties are independently established. The design must not imply that a socket/API boundary alone enforces the policy.

### R3-04 — MEDIUM: launch-record production is a blocking dependency with no owner or contract

The draft finds no tracked writer for `launch` records (O-1/S-6), but the trust chain cannot authorize any request without a valid matching launch. The recommended next step leaves the producer as an unresolved dependency.

**Required clarification:** specify the minimum launch-record writer contract and its trust boundary, or explicitly declare Broker implementation blocked until a separately reviewed launch-writer design exists. The writer must not accept client-asserted unit/InvocationID/experiment identity and must preserve the existing Ledger state machine and append-only rules. This is a technical dependency; do not invent a new authority or bypass the Ledger.

## 4. Owner-reserved open points — preserve, do not infer

- **O-4:** whether the new Broker path requires a fresh Ledger claim for periods before the legacy `GUARD_FROM=2026-08` threshold. This changes the scope of guarded access and must remain unresolved pending the Owner's explicit disposition.
- **O-5:** how the two download workflows are authorized when network acquisition is not one of READ/LIST/METADATA. Do not silently map download to READ or METADATA. Keep both callers unmigrated until the Owner resolves the policy or explicitly delegates an approved interpretation.
- **O-2/O-3/O-6/O-7/O-9/O-12:** token vocabulary, source-period-to-interval semantics, exact METADATA fields, quote file layout, OS/kernel mechanism support, and duplicate quote-lock constants remain design/verification dependencies. None is a reason to bypass DL-043.

The report's status **COMPLETE WITH DEVIATIONS** is a fair description of delivery. The deviations are candidly disclosed. They do not, however, make the design ready for implementation: R3-01 and R3-02 leave the evidence and audit contract incomplete.

## 5. Disposition and next action

**FAIL — REVISION REQUIRED.** Keep Draft 01 as historical evidence; do not overwrite it. Prepare an append-only Draft 02 and Channel B correction report addressing R3-01 through R3-04. Preserve DL-043 and leave O-4/O-5 Owner-reserved. No code, tests, guarded-data access, host/Lab/database/runtime activity, or cutover is authorized by this review.

After Draft 02 is independently reviewed, obtain the Owner's disposition on O-4/O-5 before opening an implementation task. Any implementation must also have a reviewed launch-record producer and independently verified exclusive Broker data-root permissions.
