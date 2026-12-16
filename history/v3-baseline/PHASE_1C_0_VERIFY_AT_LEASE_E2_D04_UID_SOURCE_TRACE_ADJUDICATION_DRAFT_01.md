# Phase 1C-0 — E2-D04 UID Source Trace Adjudication (DRAFT 0.1)

**Status:** DOCUMENTARY SOURCE-TRACE ADJUDICATION — WORKING REVIEW NOTE — NOT APPROVED.
**Input:** Owner-provided Claude source-trace report dated 2026-12-13, covering `/home/lab/pishadow_v3`, branch `main`, source/docs read-only inspection at approximately 08:53Z–08:54Z.
**Active thread:** E2-D04 / UID authority and task-credential semantics.
**Boundary:** This note adjudicates only the reported source findings and their implications. ChatGPT has not independently accessed the Lab repository or verified the cited files, line ranges, hashes, or search commands.

## 1. Verdict

**LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE.**

The report supports the conclusion that the requested UID chain is not implemented or evidenced in the searched V3 source scope. It does not prove that no related code exists outside that scope, in excluded archives/results, in binaries, through dynamic dispatch, or in another repository/runtime. It also does not establish that V2 is the source.

## 2. Reported findings

| Chain element | Claude-reported finding | Adjudication |
|---|---|---|
| UID allocator | No allocator found in searched V3 source. Search terms included `useradd`, `getpwnam`, `setuid`, `subuid`, `uid_map`, and `allocat*`; the only `allocate` match was an unrelated file-size comment in `data_contract/ledger_store.py:233`. | No UID producer established in searched scope. |
| UID pool record/journal | No UID/pool/allocation fields found in `ledger_v3.py` or `access_policy.py`; report says zero matches. | No V3 pool record/journal established in searched scope. |
| Access Ledger/lease | `ledger_v3.py:43` defines launch keys `{type, id, launch_id, invocation_id, unit, lease_expires_utc}`. `_prep_launch` at `ledger_v3.py:275–305` creates an experiment launch lease and indexes `st.units[unit] = (exp_id, launch_id, invocation_id)`. | Experiment launch lease, not UID lease. |
| Lease-to-pool binding | `find_launch` at `ledger_v3.py:455–463` resolves by `(unit, invocation_id)`; no UID/pool binding reported. | No allocation-to-lease identity edge established. |
| Launcher | Phase 1A/1B docs explicitly exclude launcher and OS-user/unit provisioning from their scope; launcher is described as a later trusted phase. | Not implemented in the inspected V3 scope according to the cited design docs; source absence is bounded by the report's search. |
| E2 `target_uid` caller | No E2 code and no `target_uid` symbol found in searched V3 source. | No E2 consumer/caller established in searched scope. |

The report further states that `find_launch` and `resolve_claim` are called only by tests in the searched repository, with no production caller identified there. This is a reported caller finding, not independently verified by ChatGPT.

## 3. What the result means

1. The owner-accepted authority coordinate remains a **conditional design decision**: initial user namespace of the kernel instance that owns the persistent UID pool.
2. The source trace does not identify a current V3 UID-pool-owning kernel/component, because no V3 allocator or pool implementation was found in the searched scope. The coordinate therefore cannot yet be bound to a concrete V3 producer.
3. The V3 Access Ledger lease must not be described as a UID lease. It binds an experiment launch to `unit` and `invocation_id`; the report finds no UID field or pool allocation reference in that contract.
4. There is no current V3 `target_uid` caller/consumer established by this trace. E2 target-UID comparison is therefore a future design contract, not a presently evidenced V3 behavior.
5. The accepted coordinate does not prove a producer, allocator namespace, UID preservation, mapping path, or target identity lifecycle.

## 4. V2 search disposition

**Do not search V2 as the next step.** Pi Shadow V3 is explicitly a new laboratory; V2 is legacy/shared runtime and a source of lessons, not an architecture or source of truth to copy automatically. The available project history describes the UID pool journal as a design idea and the static pool as a preferred direction rather than a final accepted implementation choice. The V3 source trace does not point to V2 as the allocator's location. A V2 search would therefore be legacy archaeology, not proof of the V3 contract.

A V2 archaeology task may be considered only if the owner explicitly asks for it, with findings kept separate from V3 architecture and never treated as V3 implementation evidence.

## 5. Remaining design boundary

The current record must distinguish three things:
- **Owner decision:** target UID authority coordinate, conditionally accepted.
- **Design proposal:** a future persistent UID pool and launcher/lease integration may supply `target_uid`; this is not yet a proven V3 implementation or final choice between static pool and other identity provisioning.
- **Implementation evidence:** absent in the searched V3 scope for allocator, pool journal, UID-bearing lease, launcher, E2 `target_uid`, and caller.

The static-pool-versus-`DynamicUser` question remains OPEN wherever the D6.6b design records it as unresolved. This note does not choose between them and does not create a new D6.6b decision.

## 6. Required next action

The next action is documentary clarification of the future V3 producer contract, not V2 source search: establish whether E2's intended `target_uid` is to be supplied by a future V3-owned persistent UID pool/launcher path, or by another explicitly named allocator. If a persistent pool is intended, its allocator, authority namespace, pool record, lease binding, and launcher handoff must be specified before E2 comparison can be operationalized. Static pool versus `DynamicUser` remains a separate unresolved design choice.

No Per-Class Draft 0.12 change is justified by this trace alone. The E2-D04 fail-closed gate remains in force. E2-D04, E2-D03, E2-D11, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED.

## 7. Limitations and provenance

- This review uses the owner-provided Claude report as its sole source for the V3 source-trace findings.
- Search scope was `/home/lab/pishadow_v3`, branch `main`, and the reported file classes/docs. `protocols/results/` and archives were excluded.
- V2 was not searched. Other repositories, external allocators, binaries, dynamic dispatch, and runtime state were not inspected.
- No DB, runtime, `/proc`, service inventory, tests, code changes, permissions, upload, commit, or push were performed by ChatGPT.
- No claim is made that the report's hashes were independently recomputed.
