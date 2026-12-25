# V3-ACCESS-004 — Completion report

**Task ID:** V3-ACCESS-004
**Execution status:** COMPLETE
**Date:** 2026-12-25

All twelve acceptance criteria are addressed by the Draft 02 text. Two results are gaps stated by design rather than closed: exact crash-safe request-bound evidence is **not achievable with current capabilities without an Owner decision (D-A or D-B)**, and Broker implementation is **BLOCKED** pending a launch-writer design. Both are allowed outcomes under the task. Nothing was implemented, run, executed or accessed outside the repository.

## Interpretation notes

- Execution-start HEAD: `0d52cb3557016998435d99f13b8f1b60f3cd12fd` (branch `task/V3-ACCESS-004-evidence-audit-contract-corrections`). Draft 01 commit: `1aa7490e34251f1326a8eb801f0024da04b4bee5`; independent review commit (an ancestor of the start HEAD, checked): `06468b45adab96451e77204aaefb008de0767867`.
- Source files named in the task were not changed between the Draft 01 commit and this start HEAD (the intervening commits add documents only); line references in Draft 02 therefore remain valid.
- Draft 02 is a complete replacement of Draft 01, carried forward unchanged except where its §0 change note says otherwise. Draft 01 and its report were not edited.
- Historical launch-writer drafts exist under `history/v3-baseline/`. They are frozen, marked NOT APPROVED in their own text, and were read only for their status header. They are cited as non-adopted evidence, not as a design source.

## Changes made

Added Draft 02 (about 490 lines; PROPOSED — NOT IMPLEMENTED; NOT APPROVED AS AN IMPLEMENTATION) and this report.

- **R3-01 (§4.5, §8a).** Traced the exposure lifecycle: `Ledger.expose` validates the whole request, then writes only the sub-intervals not yet exposed through the claim; the coalescing key is claim and interval (`ledger_v3.uncovered`); `source`, `op` and `symbol` are record fields but not part of the key; a covered interval writes no envelope; a `corr_id` is remembered only when an envelope is written; replay does not use `uncovered` and rebuilds the indexes from record contents; the behaviour is intended and tested. Draft 01's claim that the Ledger exposure is the surviving evidence of a request is withdrawn. Established property **CS**: if the exposure call returned, the interval is in the global exposure list before any read and this survives a crash. A boundary table (B1–B6 plus exit/retry) states what is durable and what can be concluded at each point. Three mechanisms are compared (A: extend the coalescing key; B: request-bound intent/completion in the existing access log; C: stated best-effort). None is chosen; the contract in force is C plus CS, and the exact decisions needed are named (D-A, D-B, and D-C only if both are rejected).
- **R3-02 (§3.3, §8, §8b).** "Exactly one audit record" is withdrawn. Request identity, scope, ordering, partial/failed reads, crash, retry, duplicate suppression (none), the access-log append facts (no lock, no fsync, no directory fsync, verified in source; concurrent-append and long-line behaviour NOT VERIFIED), and the absence of cross-store atomicity are stated. The guarantee is labelled best-effort and is not called exactly-once, at-most-once or at-least-once.
- **R3-03 (§2, §9a).** Gates G-1 to G-5 (no direct client read, Broker-only read access, no cgroup delegation/escape, UID/unit isolation, no bypass by alternate loader/import/direct access) are mandatory pre-cutover gates, all NOT VERIFIED; no cutover before independent OS-level verification. A bounded inventory of source-visible direct paths to the four roots is added.
- **R3-04 (§9b, S-6, O-1, O-13).** A minimum producer contract (L-1 to L-10) and trust boundary is given; Broker implementation is declared BLOCKED pending a separately reviewed launch-writer design.
- **O-4 and O-5** stay OPEN and Owner-reserved. During the edit I also removed a Draft 01 sentence that called the download statistics pass "the METADATA case"; Draft 02 no longer maps it to any operation.
- Part of the same edit: S-7 (only if D-A is approved), O-13 to O-15, and test-plan rows V-11 to V-13 and V-17 to V-19 updated or added (not run).

## Changed file paths

```
A  architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_02.md
A  handoffs/claude_to_chatgpt/V3-ACCESS-004-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Bounded direct-read search scope

- **Roots:** `vision_5m`, `vision_funding`, `vision_premium`, `quotes_1m` only.
- **Files searched:** tracked `*.py`, `*.sh`, `*.service`, `*.timer`, excluding `history/` and `archive/`. Test modules were seen in the matches and ignored.
- **Method:** text search for the four root names; for each non-test hit file, a second text search of its read/write calls (`glob`, `listdir`, `read_parquet`, `read_csv`, `open`, `makedirs`, `ZipFile`) tied to the path constant.
- **Findings (source-visible):** direct readers of `vision_5m` in four files; direct readers of `quotes_1m` in four files; downloaders/writers into `vision_5m`, `vision_funding` and `vision_premium` (the two `check_*` scripts and the collector); no direct reader of `vision_funding` or `vision_premium` found. Exact file and line references are in Draft 02 §9a.1.
- **Limits:** paths built indirectly or through variables not matched by the search may be missed; this is not a repository-wide audit. Which days or symbols any script reads was not traced. Source-visible access is not a statement about runtime permissions, which are NOT VERIFIED.
- Additional bounded searches: callers of the Ledger and loader entry points; the only tracked unit file (`collectors/systemd/pishadow-v3-exchangeinfo.service`) has no delegation or sandbox settings and no experiment unit exists in tracked source (NOT FOUND).

## Tests and their actual results

No test, script, benchmark, simulation or test-plan execution was run (forbidden). Checks were source reading and bounded text searches only.

| Check | Result |
|---|---|
| Read of the independent review, Draft 01, its report, DL-017, DL-018, the relevant `CURRENT_STATE.md` line, `loader.py`, `ledger_v3.py`, `ledger_store.py` (exposure, replay, locking, durability), and the existing coalescing test | PERFORMED |
| Bounded direct-read search of the four roots (above) | PERFORMED |
| Search for launch/supervisor/pidfd/systemd-run text in tracked source outside `history/`, `archive/` | PERFORMED: none found (NOT FOUND) |
| Search of Draft 02 for the withdrawn claims ("exactly one", "surviving", "exposure is durable") | PERFORMED: remaining hits are the change note and the explicit withdrawals |
| Privacy scan of Draft 02 for internal-address, host, account, path and device-name patterns | PERFORMED: clean |
| Privacy scan of this report, staged diff review, restriction to exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| SQL, database, Lab, host, systemd, process, filesystem-permission, network, Production activity | NOT RUN |
| Existing test suites and the proposed test plan | NOT RUN |

## Evidence

- Coalescing and exposure facts: `ledger_v3.py` lines 131, 338–340, 349–354, 477–479; `ledger_store.py` lines 420–438; test at `test_ledger_v3.py` lines 469–487.
- Replay and durability: `ledger_store.py` lines 88–99, 376–411 and the module docstring; `ledger_v3.py` lines 443–451.
- Access-log writer: `loader.py` lines 13–16 (append mode, one write, no lock, no fsync).
- Launch writer absence: `CURRENT_STATE.md` line 64 and the bounded search above.

## Discovered defects

1. The Ledger exposure record cannot serve as request evidence: collapsed by claim and interval, so later symbols/sources/ops over a covered interval leave nothing.
2. A retry with the same `corr_id` is detectable only if the earlier call wrote an envelope.
3. The legacy access-log writer has no lock and no fsync; Draft 01's audit-delivery wording overstated what it can deliver.
4. Draft 01 §6.1 described the download statistics pass as the METADATA case, which edged toward the Owner-reserved O-5; corrected in Draft 02.
5. The legacy `loader` module and direct readers of the quote and Vision roots remain importable and usable without any Broker; their behaviour after cutover depends entirely on gates G-1 and G-2.

## Outstanding risks

- Gates G-1 to G-5 and every OS/systemd assumption are NOT VERIFIED; the Broker is advisory without them.
- The direct-read inventory is bounded and may be incomplete.
- Stronger request-level evidence needs D-A and/or D-B; until then the audit guarantee is best-effort and some crash windows leave no request-level trace.
- Whether the Ledger may have one or two OS-level writers (producer and Broker) is OPEN (O-13).
- O-4 and O-5 are Owner-reserved and OPEN; implementation and cutover for pre-`GUARD_FROM` periods and the two download scripts are blocked.
- No test of any proposed behaviour exists or was run.

## Recommended next step

ChatGPT independent review of Draft 02, then Owner dispositions on O-4, O-5 and the evidence decisions D-A/D-B, and a separately reviewed launch-writer design (§9b), before any implementation task. The only slice that needs none of these is the pure-function change S-1 to S-3 with synthetic tests.
