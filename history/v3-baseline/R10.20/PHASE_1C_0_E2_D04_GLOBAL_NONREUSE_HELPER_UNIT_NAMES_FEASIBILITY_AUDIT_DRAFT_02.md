# PHASE 1C-0 / E2-D04 — GLOBAL NON-REUSE FEASIBILITY AUDIT FOR MATERIALIZED HELPER UNIT NAMES — DRAFT 0.2

Status: DRAFT 0.2 / DOCUMENT-ONLY SOURCE AUDIT / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-16 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Internal review by ChatGPT is not an external audit.
Task: "CLAUDE TASK — E2-D04, Global Non-Reuse Feasibility Audit for Materialized Helper Unit Names" (received 2026-12-16 05:20 Europe/Sofia as a pasted task text). Authorization: source inspection only; no implementation. Its authorization is scoped to that text.
Successor note: Draft 0.2 supersedes Draft 0.1 (SHA-256 `03432ff8ebb7d33aafebd054292460c5ee65c9c624ffebcb5b19c208234c3570`, 17,115 bytes, 122 logical lines, 121 CRLF separators, no final newline; preserved unchanged). Task: "CLAUDE TASK — E2-D04 AUDIT REPORT CORRECTION, Draft 0.2 — Precision and Provenance Corrections" (received 2026-12-16 05:26 Europe/Sofia as a pasted task text; documentation correction only, no new source audit). Four corrections applied: A (§8 item 5, Variant A semantics), B (§1 and §8 item 1, R10.19 provenance), C (§1 legend, §2.1, §3, §3 closing sentence, §8 item 7: direct versus reported Ledger evidence), D (§2.3, Feasibility Draft 0.2 reference and SHA-256). Source findings and the verdict `NOT PROVEN` are unchanged; no new technical conclusion was added.

**Final verdict: `NOT PROVEN`.** The stop condition of the task (§6) applies: the inspected sources do not contain the actual production `launch_id` generator or a helper-only caller path.

Claim classes used: `SOURCE-VERIFIED` / `OWNER-ACCEPTED` / `INFERENCE` / `NOT VERIFIED` / `OPEN`.

## 1. Baseline and inspected source scope

| Item | Value | Class |
|---|---|---|
| Task Brief `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_TASK_BRIEF_DRAFT_01.md` and R10.19 authority files | Provenance is three-fold. (1) The task text supplied to Claude contained the three accepted decisions and the audit instructions; Claude used it as the source for them. (2) The R10.19 authority files were not independently accessed by Claude from the Lab filesystem; a search under `/tmp/Project` on Lab (two levels) found no file with the brief's name or with "GLOBAL_NONREUSE", "R10.19" or "R10.18" in the name, which says nothing about whether the files exist elsewhere. (3) The R10.19 files are available as Project-backed documents in the ChatGPT Project (stated in the correction task; not independently confirmed by Claude). Claude did not independently inspect the R10.19 files or the Task Brief during this audit. | Decisions OWNER-ACCEPTED per task text; R10.19 files and Task Brief NOT VERIFIED by Claude (not independently inspected) |
| V3 repository `/home/lab/pishadow_v3` | HEAD `d0f4d1581f08df5c54cec14849de086327051f23`, 20 `git status` entries (the Ledger files `ledger_v3.py`, `ledger_store.py`, `strict_json.py`, `measure_ledger_v3.py`, `test_ledger_v3.py` are untracked research code, not an accepted/deployed implementation) | SOURCE-VERIFIED |
| V2 repository `/home/lab/research_platform_v2` | HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42` | SOURCE-VERIFIED |
| Inspected files | `data_contract/ledger_v3.py` SHA-256 `2de491f334747e2f6426a4ac406b1491767e351b7953709e7989e02b7abe2829` (the copy at `/tmp/p1b_v7/data_contract/ledger_v3.py` has the same hash and is not a separate source); `data_contract/test_ledger_v3.py` SHA-256 `4894481d5db936dd0ce46d8fd58c0d233eb8905d06df4080dad1028ef4437bda` | SOURCE-VERIFIED |
| Documents consulted | Contract Draft 2.4 (`R10.12/…WRITER_INTEGRATION_CONTRACT_DRAFT_24.md`, `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3`); Data Contract Trace Draft 0.1 (`e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`) | SOURCE-VERIFIED as documents only (identity by hash); their reported findings are not independently verified in this audit unless stated |

Provenance labels used in §2–§4 for Ledger behavior: **[direct]** = behavior seen in the lines of `ledger_v3.py` (or `test_ledger_v3.py`) quoted by line number in this audit; **[reported]** = behavior stated by Contract Draft 2.4 or Data Contract Trace Draft 0.1 that this audit did not re-verify in source; **[not verified here]** = not independently verified in this audit. No additional file was inspected to close any gap.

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
| What guarantees uniqueness? | **[direct]** Within the Ledger only, at the time a launch/resume record is applied: `ledger_v3.py:283–285` rejects a record whose `launch_id`, `invocation_id` or `unit` is already in `st.launch_ids`, `st.invocations` or `st.units` with `DUPLICATE_ID`; `:302` adds the accepted ids (`st.launch_ids.add(lid)`); the only references to `launch_ids` in the file are `:132` (initialization), `:284` and `:302`. Trace Draft 0.1 G3 is consistent: `launch_id` exists only once the record is appended. **[reported by Contract Draft 2.4; not verified here]** The indexes are not removed by close, lease lapse or expiry and are reconstructed by replay. **[direct]** No guarantee exists on the generation side. | Direct parts SOURCE-VERIFIED; reported part NOT VERIFIED here |
| Temporal scope of that guarantee | **[direct]** The check and insertion at `:283–285` and `:302` are the only places in `ledger_v3.py` that consult or fill `launch_ids`; nothing in the inspected file creates or consults an id before that. **[reported by Contract Draft 2.4]** The indexes persist across close, lease lapse and expiry and are rebuilt by replay. **[not verified here]** Durable append, replay and the retention of the Ledger history were not independently verified in this audit. | Direct part SOURCE-VERIFIED; durability, replay and retention NOT VERIFIED here |
| Does it retain or consult previous generated IDs? | **[direct]** The only insertion into the Ledger's `launch_ids` set is at `:302` for launch/resume records; no code consults any other set of previously generated ids. Retention of that set beyond the running process is **[reported]** (see above) and **[not verified here]**. A generator is not present, so the question has no answer for any generator. | Direct part SOURCE-VERIFIED; retention NOT VERIFIED here |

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
| Is the mapping deterministic and reversible under the accepted decision? | No mapping exists in source: `unit` and `launch_id` are independent caller inputs; the regex for `unit` does not embed `launch_id`. The test fixture embeds `xid` and a counter, not the `launch_id`. Feasibility and Constraints Draft 0.2 (`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md`, SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`, the manifest value; the Lab file was hashed and matches) and the later, separate Feasibility Draft 0.2 (`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_DRAFT_02.md`, SHA-256 `086e8d51ec36e8959c4f3663354ef24e571f9dcb152a9978fc3afafdedb81ff3`) treat a mapping only as a design candidate. (Draft 0.1 cited only the second hash, under the ambiguous name "Feasibility Draft 0.2"; the two are different files. The source documents are not modified.) | SOURCE-VERIFIED (absence); mapping itself OPEN |
| Does the unit name preserve the original identity without ambiguity? | Cannot be assessed: no name materialization exists. | NOT VERIFIED |

## 3. Uniqueness guarantee

| Phase | What is guaranteed | What is not | Class |
|---|---|---|---|
| Before materialization (generation) | Nothing: no generator, no allocator, no consulted history exists in the searched sources. Option A places pre-append uniqueness with the trusted generator/caller; that component is not present in source. | Any uniqueness of a newly generated `launch_id` against previously generated or materialized ones. | OWNER-ACCEPTED (responsibility); SOURCE-VERIFIED (absence of the component) |
| After materialization, before append | Nothing in source. The Ledger has not seen the record (Trace G3). | Detection of reuse of a materialized name that never reaches append (a pre-append abort or a failed helper-only activation). | SOURCE-VERIFIED |
| After append | **[direct]** Re-use of the same `launch_id`, `invocation_id` or `unit` is rejected by the check at `:283–285` for records already applied to the Ledger state (`:302`). Whether that state survives a restart is **[reported]** / **[not verified here]**. | Anything for names that were materialized but never appended. | SOURCE-VERIFIED (code lines); durability NOT VERIFIED here |
| After release/unload | For appended attempts: **[reported by Contract Draft 2.4; not verified here]** the Ledger indices persist (not removed on close, lease lapse or expiry) and are rebuilt by replay. For helper-only/pre-append names: **[direct, by the logic of `:283–302`]** no Ledger evidence exists because they were never applied to the Ledger; manager state no longer carries the name after unload (accepted Reading X); journal retention and completeness are NOT VERIFIED and were not inspected. | Any permanent record of a helper-only name. | Absence of Ledger evidence for never-appended names: SOURCE-VERIFIED; Ledger persistence for appended attempts: NOT VERIFIED here (reported); journal: NOT VERIFIED |

The Ledger's duplicate check after append cannot, by itself, prove uniqueness before unit materialization (task §4). Direct evidence for this audit: the check at `:283–285` and the insertion at `:302` are the only places in `ledger_v3.py` that reference `launch_ids`, so the check concerns only ids of records presented to the Ledger; Trace Draft 0.1 G3 reports that `launch_id` has no existence before append. No pre-append uniqueness is proven.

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

1. Provenance (Correction B): the task text supplied to Claude contained the three accepted decisions and the audit instructions. The R10.19 authority files and the Task Brief were not independently accessed or inspected by Claude from the Lab filesystem (not found under `/tmp/Project` on Lab, which does not bear on their availability elsewhere); they are available as Project-backed documents in the ChatGPT Project (stated in the correction task; not independently confirmed by Claude). Variant A and the other accepted decisions are OWNER-ACCEPTED per the task text.
2. Searches were text searches of working trees; Git history, other branches, other hosts, binary files and compressed archives were not searched.
3. `ledger_v3.py` is untracked research code, not an accepted or deployed implementation.
4. Journal retention/completeness, unit-file representations and any other host-managed trace of a materialized name were not inspected (prohibited) and are NOT VERIFIED.
5. Variant A (Correction A): Variant A is OWNER-ACCEPTED (2026-12-16). A unit name already materialized for any Pi Shadow launch preparation must never be reused, including after systemd releases/unloads the unit; this includes failed pre-append helper-only activations; a later attempt requires a fresh `launch_id` and mapped unit name. This audit evaluates feasibility under that accepted rule and does not leave reuse semantics undecided. The implementation/enforcement mechanism for the rule remains OPEN / NOT PROVEN. UNIT-SCOPE-05 Option B (no permanent project-level identity history for helper-only activations) is preserved, neither weakened nor reinterpreted. The unit mechanism (static/template/transient), encoding, prefix, suffix and parser remain unselected.
6. Everything in §4 marked INFERENCE is not a basis for the verdict.
7. Ledger durability provenance (Correction C): Ledger durable append, replay, and retention/reconstruction of the identity indexes are reported by Contract Draft 2.4 (historical subsection) and are not independently verified in this audit; no additional file was inspected to close this gap. Only the behaviors tied to quoted `ledger_v3.py` lines are direct.

## 9. Non-authorization statement

This audit authorizes no implementation, code or configuration or unit edit, test, build, database or Access Ledger operation, journal or systemd manager inspection, runtime/filesystem inspection, production action, registry/journal/manifest/allocator/identity store, architecture or policy change, commit or push. It changes no accepted owner decision and no gate or status: E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED.