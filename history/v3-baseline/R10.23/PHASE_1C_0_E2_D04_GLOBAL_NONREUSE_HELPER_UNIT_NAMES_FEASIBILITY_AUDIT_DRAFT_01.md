# PHASE 1C-0 / E2-D04 — GLOBAL NON-REUSE FEASIBILITY AUDIT FOR MATERIALIZED HELPER UNIT NAMES — DRAFT 0.1

Status: DRAFT 0.1 / DOCUMENT-ONLY SOURCE AUDIT / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-16 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Internal review by ChatGPT is not an external audit.
Task: "CLAUDE TASK — E2-D04, Global Non-Reuse Feasibility Audit for Materialized Helper Unit Names" (received 2026-12-16 05:20 Europe/Sofia as a pasted task text). Authorization: source inspection only; no implementation. Its authorization is scoped to that text.

**Final verdict: `NOT PROVEN`.** The stop condition of the task (§6) applies: the inspected sources do not contain the actual production `launch_id` generator or a helper-only caller path.

Claim classes used: `SOURCE-VERIFIED` / `OWNER-ACCEPTED` / `INFERENCE` / `NOT VERIFIED` / `OPEN`.

## 1. Baseline and inspected source scope

| Item | Value | Class |
|---|---|---|
| Task Brief `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_TASK_BRIEF_DRAFT_01.md` | A search under `/tmp/Project` (two levels) found no file with this name or with "GLOBAL_NONREUSE" or "R10.19"/"R10.18" in the name. The brief and the R10.19 authority baseline were NOT accessed; the three accepted decisions are taken from the task text. | NOT VERIFIED (brief, R10.19); decisions OWNER-ACCEPTED per task text |
| V3 repository `/home/lab/pishadow_v3` | HEAD `d0f4d1581f08df5c54cec14849de086327051f23`, 20 `git status` entries (the Ledger files `ledger_v3.py`, `ledger_store.py`, `strict_json.py`, `measure_ledger_v3.py`, `test_ledger_v3.py` are untracked research code, not an accepted/deployed implementation) | SOURCE-VERIFIED |
| V2 repository `/home/lab/research_platform_v2` | HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42` | SOURCE-VERIFIED |
| Inspected files | `data_contract/ledger_v3.py` SHA-256 `2de491f334747e2f6426a4ac406b1491767e351b7953709e7989e02b7abe2829` (the copy at `/tmp/p1b_v7/data_contract/ledger_v3.py` has the same hash and is not a separate source); `data_contract/test_ledger_v3.py` SHA-256 `4894481d5db936dd0ce46d8fd58c0d233eb8905d06df4080dad1028ef4437bda` | SOURCE-VERIFIED |
| Documents consulted | Contract Draft 2.4 (`R10.12/…WRITER_INTEGRATION_CONTRACT_DRAFT_24.md`, `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3`); Data Contract Trace Draft 0.1 (`e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`) | SOURCE-VERIFIED (as documents; "as reported" subsections are not independent verification) |

Searches performed (read-only text searches of file contents in the two working trees, `.git` excluded):
1. `launch_id` across all files of the V3 working tree: occurs only in `data_contract/ledger_v3.py` and `data_contract/test_ledger_v3.py`.
2. `launch_id` across the V2 working tree: no occurrence.
3. ID-generation primitives in V3 Python files (`uuid`, `secrets`, `token_hex`, `token_urlsafe`, `urandom`, `random.`, `getrandbits`, `SystemRandom`, `time_ns`, `monotonic`): no hit in code that produces a `launch_id`. `time_ns` occurs only in `ledger_store.py` lines 109, 123, 267 (quarantine/aborted/resolved file-name suffixes); `random`/`np.random` occurs in research protocol scripts (`protocols/*.py`, `audits/vision_rest_arbiter.py`) unrelated to launch identity.
4. `systemd-run`, `StartTransientUnit`, `pishadow-exp`, `helper-only`, `helper_only` across both working trees (outside `.git`): hits only in `ledger_v3.py:31` and `test_ledger_v3.py:43,110`.

Not inspected (prohibited or out of scope): databases, the Access Ledger file, journal, systemd manager, host/runtime/filesystem state, `/proc`, permissions, any unit listing. The searches are of the working trees as they stood at the HEAD/status above; Git history and other hosts were not searched.

## 2. Producer / caller / consumer trace

### 2.1 Producer (A)

| Question | Finding | Class |
|---|---|---|
| Where is `launch_id` created? | **No production producer was found.** No function creating a `launch_id` exists in the V3 or V2 working trees. The Ledger does not generate it: it validates the supplied string against `_REF = re.compile(r'[A-Za-z0-9-]{8,64}', _A)` (`ledger_v3.py:29`; `_str(...)` at `:78–82` uses `fullmatch`) and reads it from the incoming record (`:283`). | SOURCE-VERIFIED (absence within the searched scope) |
| Is a generator called in the launch-preparation path? | Nothing to call: no generator exists in the searched scope. Contract Draft 2.4 line 26 and Trace Draft 0.1 G1/G3 independently report no producer for `launch_attempt_ref`, UID-lease records, planned unit names or durable pre-activation reservation, and that `launch_id` has no existence before append; the Trace limits this to searched scope ("NOT FOUND IN SEARCHED SCOPE"). | SOURCE-VERIFIED (documents); no claim of global absence |
| What guarantees uniqueness? | Within the Ledger only, after the fact: at append, a launch/resume record whose `launch_id`, `invocation_id` or `unit` is already in the Ledger state is rejected with `DUPLICATE_ID` (`ledger_v3.py:283–285`); accepted ids are then added to the in-memory sets (`:301–302`, `st.launch_ids.add(lid)`; `State.units`/`launch_ids` are per the Contract 2.4 report not deleted by close, lease lapse or expiry and are rebuilt by replay). No guarantee exists on the generation side. | SOURCE-VERIFIED |
| Temporal scope of that guarantee | From the moment a record is durably appended and replayed forward for as long as the Ledger history is retained and replayed. Nothing exists before append. | SOURCE-VERIFIED (code lines above); retention of the Ledger history itself is not inspected |
| Does it retain or consult previous generated IDs? | The Ledger retains only IDs of appended launch/resume records. A generator is not present, so the question has no answer for any generator. | SOURCE-VERIFIED |

### 2.2 Callers (B)

| Question | Finding | Class |
|---|---|---|
| Which callers invoke a generator? | None found (no generator). | SOURCE-VERIFIED (searched scope) |
| Which caller creates IDs for helper-only activations? | None found; no helper-only activation code, trusted launcher, Coordinator, `systemd-run` or `StartTransientUnit` call exists in the searched working trees (search 4). | SOURCE-VERIFIED (searched scope) |
| Do helper-only and durable launch attempts use the same generator? | Not determinable: neither path exists in source. | NOT VERIFIED |
| Is there a caller that bypasses the generator? | The only code that builds a `launch_id` string is the test fixture `launch_rec` in `test_ledger_v3.py:42`, `'launch-%s-%d' % (xid, n)` with `unit` `'pishadow-exp-%s-%d.service' % (xid, n)` and `invocation_id` from `hash((xid, n))`. It is a test fixture, not a production generator, and is not a caller of any generator. | SOURCE-VERIFIED |

### 2.3 Consumers (C)

| Question | Finding | Class |
|---|---|---|
| Where is `launch_id` consumed? | `ledger_v3.py`: schema key (`:43` `LAUNCH_KEYS`, `:45` `CLOSE_KEYS`); duplicate check and recording at append (`:283–285`, `:301–302`); close and later transitions compare the stored launch identity (`:363`, `:461`). | SOURCE-VERIFIED |
| Where is the systemd unit name materialized? | Not in any inspected source. The Ledger takes `unit` as caller input validated by `_UNIT = re.compile(r'pishadow-exp-[A-Za-z0-9._-]{1,120}\.service', _A)` (`:31`) and does not check it against `launch_id` or systemd (Trace Draft 0.1 G2). No code creates, loads or starts any unit. | SOURCE-VERIFIED |
| Is the mapping deterministic and reversible under the accepted decision? | No mapping exists in source: `unit` and `launch_id` are independent caller inputs; the regex for `unit` does not embed `launch_id`. The test fixture embeds `xid` and a counter, not the `launch_id`. Feasibility Draft 0.2 (`086e8d51ec36e8959c4f3663354ef24e571f9dcb152a9978fc3afafdedb81ff3`) treats a mapping only as a design candidate. | SOURCE-VERIFIED (absence); mapping itself OPEN |
| Does the unit name preserve the original identity without ambiguity? | Cannot be assessed: no name materialization exists. | NOT VERIFIED |

## 3. Uniqueness guarantee

| Phase | What is guaranteed | What is not | Class |
|---|---|---|---|
| Before materialization (generation) | Nothing: no generator, no allocator, no consulted history exists in the searched sources. Option A places pre-append uniqueness with the trusted generator/caller; that component is not present in source. | Any uniqueness of a newly generated `launch_id` against previously generated or materialized ones. | OWNER-ACCEPTED (responsibility); SOURCE-VERIFIED (absence of the component) |
| After materialization, before append | Nothing in source. The Ledger has not seen the record (Trace G3). | Detection of reuse of a materialized name that never reaches append (a pre-append abort or a failed helper-only activation). | SOURCE-VERIFIED |
| After append | Re-use of the same `launch_id`, `invocation_id` or `unit` is rejected at append for records in the Ledger history (`:283–285`). | Anything for names that were materialized but never appended. | SOURCE-VERIFIED |
| After release/unload | For appended attempts: the Ledger indices persist (not removed on close/lease lapse/expiry, per the Contract 2.4 source report, rebuilt by replay). For helper-only/pre-append names: no Ledger evidence (they were never appended); manager state no longer carries the name after unload; journal retention and completeness are NOT VERIFIED and were not inspected. | Any permanent record of a helper-only name. | SOURCE-VERIFIED (Ledger logic); NOT VERIFIED (journal) |

The Ledger's duplicate check after append cannot, by itself, prove uniqueness before unit materialization (task §4); this audit confirms that from the code: the sets are filled only inside the append path.

## 4. Helper-only lifecycle

Traced sequence: `launch_id` generation → unit-name materialization → systemd activation → possible pre-append abort → release/unload → later `launch_id` generation.

| Step | Source evidence | Class |
|---|---|---|
| launch_id generation | no generator in searched scope | SOURCE-VERIFIED (absence) |
| unit-name materialization | no code materializes a name | SOURCE-VERIFIED (absence) |
| systemd activation | no activation code in V3/V2 working trees | SOURCE-VERIFIED (absence) |
| possible pre-append abort | by accepted Option B such an activation is an aborted preparation (no worker `ExecStart=`, no broker authorization); no code implements or records it | OWNER-ACCEPTED; SOURCE-VERIFIED (no implementation) |
| release/unload | no code observes or records unload | SOURCE-VERIFIED (absence) |
| later `launch_id` generation | no generator, hence no consulted history | SOURCE-VERIFIED (absence) |

**Does a materialized helper-only name leave existing evidence?** No existing source-evidenced record: the Ledger never sees it. Whether the host leaves other traces (journal records, other host-managed representations) is not established and is not assumed in either direction; it depends on the unit mechanism (OPEN) and host state and was not inspected (prohibited). Class: NOT VERIFIED.

**Is such evidence sufficient to enforce permanent non-reuse?** Not established. A generator that enforces permanent non-reuse of helper-only names without any permanent identity history, any new persistence, systemd manager state after release, or journal retention/completeness cannot be shown from the present sources, because none of the generator, its callers or its consulted evidence exists in them. Observation (INFERENCE, not a verdict basis): the accepted constraints exclude every stateful source named in the task (history, registry/allocator, manager state after release, journal), so a non-reuse proof would have to come from a property of the generator itself; no generator is available to examine, and random generation is not a proof of global uniqueness (task §4).

## 5. Compatibility matrix

| Requirement | Existing evidence | Result |
|---|---|---|
| Variant A: permanent non-reuse of any materialized Pi Shadow launch-preparation unit name, including after unload and failed pre-append helper-only activations (OWNER-ACCEPTED per task text, 2026-12-16) | No generator, no helper-only caller path, no materialization code in searched source; Ledger check covers appended records only | NOT PROVEN |
| UNIT-SCOPE-05 Option B (no permanent project-level identity history for helper-only activations) | Nothing in source creates such history; the Ledger indices cover appended launch/resume attempts only | Not contradicted by source; compatibility of any generator NOT VERIFIED (none exists) |
| Launch Attempt Identity Option A (`launch_attempt_ref = launch_id`; Ledger does not generate it; pre-append uniqueness belongs to the trusted generator/caller) | `ledger_v3.py:29, 78–82, 283–285`: caller input, validated, uniqueness checked only at append; no generator in source | Consistent on the Ledger side (SOURCE-VERIFIED); the generator/caller side is not present (NOT PROVEN) |
| No new persistence authority | This audit created none; the only existing identity store is the Ledger's append history; no allocator or registry is introduced by this document | Preserved (no change made); feasibility of non-reuse without one is NOT PROVEN |
| Helper-only activations covered | Helper-only names never reach Ledger append; no other source covers them | NOT PROVEN (not covered by existing evidence) |

## 6. Verdict

**`NOT PROVEN`**

Reason (stop condition, task §6): the currently available source documents do not prove the actual production `launch_id` generator and its helper-only caller path. The verdict is not `FEASIBLE — EXISTING MECHANISM PROVEN` because no mechanism exists in the inspected source to be proven. It is not `NOT FEASIBLE UNDER CURRENT ACCEPTED CONSTRAINTS` because incompatibility with the constraints cannot be demonstrated for a generator that is not present to be examined; the accepted constraints themselves are not shown to be contradictory.

Inspected source scope at the stop: the V3 and V2 working trees listed in §1 (searches 1–4), the two Ledger files, and Contract Draft 2.4 and Trace Draft 0.1 as documents. Nothing broader was investigated.

## 7. Exact missing source / evidence and minimal next step

- **Missing:** the source of the actual production `launch_id` producer/generator and of the trusted caller that prepares a helper-only activation (its call path through unit-name materialization to activation), together with whatever evidence that producer consults. In the searched sources this component does not exist, the Brief and R10.19 were not available to the executor, and no other location was indicated.
- **Minimal next step:** the owner (or the brief's author) identifies the existing component and its location (path/revision) that is meant to be the production `launch_id` generator and helper-only caller, or confirms that no such component exists yet. If it exists, the same trace (producer, callers, consumers, lifecycle) can then be run on it. If none exists, the finding is that the accepted Option A responsibility currently has no implementing component to audit. This audit proposes no architecture and no workaround.

## 8. Open items and limitations

1. The Task Brief and the R10.19 authority baseline were not accessed (not found under `/tmp/Project`); Variant A is taken from the task text and is OWNER-ACCEPTED only on that basis.
2. Searches were text searches of working trees; Git history, other branches, other hosts, binary files and compressed archives were not searched.
3. `ledger_v3.py` is untracked research code, not an accepted or deployed implementation.
4. Journal retention/completeness, unit-file representations and any other host-managed trace of a materialized name were not inspected (prohibited) and are NOT VERIFIED.
5. The unit mechanism (static/template/transient), encoding, prefix, suffix and parser remain unselected; reuse semantics after release are not interpreted here (Variant A states non-reuse; this document does not reconcile it with the earlier Option B sentence, which is outside this audit's scope).
6. Everything in §4 marked INFERENCE is not a basis for the verdict.

## 9. Non-authorization statement

This audit authorizes no implementation, code or configuration or unit edit, test, build, database or Access Ledger operation, journal or systemd manager inspection, runtime/filesystem inspection, production action, registry/journal/manifest/allocator/identity store, architecture or policy change, commit or push. It changes no accepted owner decision and no gate or status: E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED.