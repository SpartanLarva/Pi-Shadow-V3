# V3-ACCESS-003 — Completion report

**Task ID:** V3-ACCESS-003
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-25

The design draft is delivered. Two acceptance points are met only in part, for reasons found in the source (see Deviations). Nothing was implemented, run, executed or accessed outside the repository.

## Interpretation notes

- Execution-start HEAD: `bf0e9f68d7f647bee867283e8acb1f8b61cd6c97` (branch `task/V3-ACCESS-003-broker-ledger-loader-design`). All line references in the draft are to this commit.
- DL-043 was applied as written. Physical/API choices (socket flow, Broker-side reads, purpose tokens, required `op`/`symbols`/`purpose` arguments, sequencing) are labelled design details in the draft, not Owner decisions.
- OS and systemd properties (peer credentials, pidfd, cgroup membership, manager `InvocationID`) could not be checked: the task forbids host inspection and external research. They are written as ASSUMPTION / NOT VERIFIED, not as facts.

## Deviations

1. **Acceptance 7 (operation grounded in actual caller behavior) is met only partly.** `check_quotes_days` has no caller outside tests, so its LIST/METADATA rule rests on its docstring, not on caller behavior; the draft says so and invents no finer rule. The two real `check_*` callers (`protocols/funding_contract.py`, `protocols/prem_contract.py`) perform a **network download followed by a statistics pass over file content**. A network download is not one of READ/LIST/METADATA; the draft proposes an explicit required `op` argument and leaves the download mapping as OPEN (O-5).
2. **Acceptance 2 (trust chain) is a design, not a proof**, for the reason in the interpretation notes. The preferred PID-reuse mechanism and the weaker fallback are both written with their residual risks (O-9).

## Changes made

Added one design draft (337 lines, PROPOSED — NOT IMPLEMENTED; NOT APPROVED AS AN IMPLEMENTATION) and this report. Key content:

- **Source baseline** with line references for the loader, Ledger v3, store, territory module and Phase 1A policy; real-caller table.
- **Trust chain** T1–T7 and a fail-closed table; what is proven versus assumed; identity granularity is "live process in the active unit instance", not "registered binary" (DL-043 scope, O-8).
- **Claim selection:** the Broker iterates the launch's claims itself; a claim is applicable only if it authorizes every symbol and interval; exactly one is required; zero or several deny; the client supplies no claim id, role, experiment, component or time.
- **Purpose gap (`_access` lines 309–332):** minimal fix is a required `purpose` on `resolve_claim`, compared for exact equality with the stored grant purpose. It is deliberately not placed inside `_access`, because `_access` runs on replay of historical exposure records, which carry no purpose (key set at line 44). Grants are immutable after registration, so there is no check-to-append gap for purpose.
- **`symbol=None` gap (line 324):** the Broker-facing function rejects `None`; `_access` is unchanged for replay; LIST/METADATA/READ all require an explicit symbol set validated against the whole territory (never intersected) and against the grant before the Ledger is consulted for exposure; no directory scan filtered afterwards.
- **Loader mapping table** for all seven entry points with call-site counts.
- **Ordering P1–P10:** territory before Ledger before exposure before any file access; exposure durable before data; exactly one audit record per request in the existing `access_log.jsonl`.
- **Legacy and cutover:** no conversion, no fallback, the active loader is unchanged by this task, Phase 1A is not wired, the quote lock stays.
- **Smallest source changes** S-1…S-6, **synthetic test plan** V-1…V-16 (not run), and open points O-1…O-12.

## Changed file paths

```
A  architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_01.md
A  handoffs/claude_to_chatgpt/V3-ACCESS-003-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Tests and their actual results

No test, script, benchmark or simulation was run (forbidden). The checks below are bounded text searches and source reading only.

| Check | Result |
|---|---|
| Read: `data_contract/loader.py`, `ledger_v3.py`, `ledger_store.py` (API and exposure/refresh parts), `registry_contract.py`, `access_policy.py`, `observation_territory.py`, DL-043, the two real `check_*` callers | PERFORMED |
| Search of tracked `*.py` for callers of the seven loader entry points (outside `history/`, `archive/`) | PERFORMED: `load(` 28 lines, `load_funding(` 3, `load_premium(` 1, `load_quotes(` 3, `check_funding_months` 1, `check_premium_months` 1, `check_quotes_days` 0 non-test |
| Search for callers of `resolve_claim` and `find_launch` | PERFORMED: only the ledger module and its test module |
| Search for a writer of `launch` records | PERFORMED: none found outside the ledger library and its tests (NOT FOUND) |
| Text check that the 910 manifest symbols fit the ledger symbol pattern | PERFORMED: no non-matching symbol |
| Privacy scan of the draft for internal-address, host, account, path and device-name patterns | PERFORMED: clean |
| Privacy scan of this report, staged diff review, restriction to exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| Any SQL, database, Lab, host, systemd, process, filesystem (data/registry), network or Production activity | NOT RUN |
| The existing test suites | NOT RUN |

## Evidence

- Source facts are cited by file and line in the draft, §1.
- The observation that the Ledger exposure record has no purpose and allows a null symbol is from `ledger_v3.py` lines 44 and 341–347; that replay reaches `_access` is from lines 443–451.
- The real purpose strings in `protocols/exec1.py` (line 5), `protocols/exec2.py` (line 6) and `protocols/exec1_report.py` (line 8) are long prose sentences, while the ledger accepts only `[a-z_]{1,32}` (line 33).

## Discovered defects

1. `check_funding_months`, `check_premium_months` and `check_quotes_days` take no symbols and perform no territory check, so what a LIST/METADATA pass enumerates is not validated today.
2. `_access` ignores the grant purpose and treats `symbol=None` as "skip the symbol test" (the two gaps named by the task, confirmed).
3. Quote purposes are free prose in all three real callers; an exact match needs a token.
4. A non-`TerritoryError` exception in the territory boundary escapes without an audit record.
5. The quote holdout is defined twice (`loader.py` 111 and `registry_contract.py` 35).
6. Exposure coalescing is interval-level, so after the first exposure through a claim, later symbols/sources/ops over the same interval leave no ledger record; per-symbol evidence exists only in the audit log.
7. No writer of launch records exists in tracked source, so the Broker's input is not produced yet.

## Outstanding risks

- The OS/systemd chain is entirely ASSUMPTION; filesystem permissions that make the Broker the only reader of the data roots are NOT VERIFIED and the boundary is advisory without them.
- Whether the file-period to ledger-interval mapping matches data time per source is OPEN (the ledger does not encode source time semantics).
- O-4 (whether reads before 2026-08 need a claim) and O-5 (mapping of network downloads) may be Owner-reserved policy and are not decided.
- Multi-symbol quote-file layout is NOT VERIFIED.
- No test of the proposed behavior exists or was run.

## Recommended next step

ChatGPT independent review of the draft, then an Owner ruling on O-4 and O-5 and a decision on who writes launch records (O-1), before any implementation task is opened. The first safe implementation slice is S-1 to S-3 (pure functions plus synthetic tests V-1 to V-6 and V-16), which need no host.
