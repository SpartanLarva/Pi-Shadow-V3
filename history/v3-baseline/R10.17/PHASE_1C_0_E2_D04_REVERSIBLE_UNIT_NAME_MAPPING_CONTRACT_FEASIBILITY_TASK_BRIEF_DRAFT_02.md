# PHASE 1C-0 / E2-D04 — REVERSIBLE UNIT-NAME MAPPING CONTRACT — FEASIBILITY AND CONSTRAINTS — TASK BRIEF — DRAFT 0.2

Status: DRAFT 0.2 / PROPOSED BOUNDED DOCUMENTARY TASK / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-15. Author: Claude (proposal for ChatGPT review and owner approval to start).
Successor note: Draft 0.2 supersedes Draft 0.1 (`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_01.md`, SHA-256 `3f4fb97d8e7b55fdf396c6fdaaa032c6e45670df1d49606707ce05a0fb9e1766`, preserved unchanged). Changes: §1 pointer to the R10.17 decision record successor; §3 item 1 cites the exact source file and SHA-256 with its identity limitation. Scope, deliverable, exit criteria and non-authorization are unchanged. The brief remains PROPOSED / NOT APPROVED until a separate explicit owner approval; the specification work has not started.

## 1. Basis

Owner-accepted (2026-12-15): Alternative 1 (reversible / embedded mapping) and Reading X (existing host-managed representation); see `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md` (SHA-256 `2e5b19e64fd83f1e36d391059edd9dc3852920e77cf9ad92957ceeb9344f2427`). Option A and `HD-E2-D04-UNIT-SCOPE-05` Option B are unchanged. The unit mechanism (static / template / transient) is OPEN.

## 2. Objective

Produce one documentary specification-feasibility draft, "Reversible Unit-Name Mapping Contract — feasibility and constraints", that determines what must be specified and proven for an enumerated, already-materialized unit name to identify or recover its originating `launch_id`. It does not choose a concrete encoding or unit mechanism unless existing accepted evidence uniquely determines it.

## 3. What the draft must specify and prove (or mark NOT VERIFIED)

1. Reversible encoding of the accepted `launch_id` character set (source-backed pattern: `[A-Za-z0-9-]{8,64}`, from `PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md`, SHA-256 `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`; the Ledger does not generate it). Source identity: the Lab file `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md` (21,341 bytes) was hashed in this task and its SHA-256 equals `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`, the hash reported in the task text for the two mounted copies (reported identical by `cmp`). The mounted copies themselves were not accessed by the executor; their identity rests on the task text. Lab identity of the document is therefore verified by hash equality for the Lab file only.
2. Systemd unit-name permitted characters and length constraints, supported by authoritative source references (candidate: systemd.unit(5)). Any constraint without an authoritative reference is NOT VERIFIED.
3. Deterministic mapping and injectivity (distinct `launch_id` values must not yield the same name).
4. Collision handling, including pre-append uniqueness as the generator's responsibility under Option A.
5. Namespace / prefix separation from unrelated units.
6. Parsing rules, and rejection of malformed or foreign names.
7. Compatibility with accepted per-attempt unit identity and `HD-E2-D04-UNIT-SCOPE-05` Option B (non-reuse for durable Ledger attempts; no permanent identity history for helper-only pre-append activations; reuse outside policy until systemd has released/unloaded the unit).
8. What happens when the name is unloaded and no journal record is retained (expected: no recovery; state this explicitly).

## 4. Deliverable

A single documentary draft with: requirement table (requirement / source / status `VERIFIED-BY-SOURCE` or `NOT VERIFIED`), the constraints above, a list of open owner decisions, and an explicit non-authorization statement. Open owner decisions are listed, not made.

## 5. Out of scope

Any registry, manifest, metadata store or persistence mechanism; choice of static / template / transient; persistence, lifecycle, lease, release or reuse mechanisms; changes to windows 2–4, G-D, G-E or G-F; code, configuration, runtime/systemd, DB, Ledger, tests, permissions, production, commit or push.

## 6. Exit criteria

The draft states, for each of items 1–8, what is specified, what is proven by an authoritative source, and what remains NOT VERIFIED; and it states that deterministic reversible naming is not, by itself, proof of attestation, E2 completion, Ledger append, release, safe reuse or host-restart recovery.

## 7. Non-authorization

This brief is a proposal for a bounded specification task. It authorizes nothing, selects no encoding or mechanism, and changes no status or gate.