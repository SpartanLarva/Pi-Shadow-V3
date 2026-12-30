# V3-RESEARCH-ARCH-001-R61 — Independent review

**Verdict: PASS WITH LIMITATIONS**

**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R61-f6-release-conflict-hold-implementation`  
**Reviewed task tip:** `72e0c03a25f02b848b0a2d602a123af30c8cdc3a`  
**Implementation commit:** `053b3a84624ea53c602a4ea9184b1df9a5b2fdbe`  
**Report commit:** `72e0c03a25f02b848b0a2d602a123af30c8cdc3a`  
**Contract:** DL-069; exact accepted R60 proposal blob `6c9629560388026060eb483c7f1080778b215572`.

## 1. Scope and review method

Reviewed the complete current contents of:
- `sql/rss_release_conflict_hold.sql` (blob `a1b8447d3af65cd144fc22b50e033841464232f4`);
- `sql/test_rss_release_conflict_hold.py` (blob `a8e90553ac477fbb414076d70b4f3384827fe235`);
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R61-REPORT.md` (blob `8dd3e65b21882964b29eb9d8fc35db73d6d33182`);
- the accepted R60 clarification and the DL-058-pinned R50-C1 source contract, including the F6 signature, slot-event shape, dispositions and EXECUTE grant declaration;
- the R59 F5 source and offline tests to compare existing function/test conventions.

Compared R60 and R61 branches through GitHub. R61 is 5 commits ahead and 0 behind the R60 base. The complete branch delta contains six paths: two state-document modifications, the R61 Channel A task, the R61 Channel B report, the new F6 SQL file and the new F6 static test file. The scoped implementation/report delta is exactly the three new R61 files; no existing SQL/schema/writer source is modified.

This is an independent source and contract review. I did not run pytest, PostgreSQL, Lab, database or runtime checks in this review environment. Test results below are therefore attributed to Claude's report, not represented as independently rerun.

## 2. Contract conformance

No blocking source-level deviation from DL-069 was identified.

| Contract requirement | Review result |
|---|---|
| D-1: P0 barrier is the first executable statement, before argument checks and locks; no second check | PASS |
| D-2: the four required resolution arguments are checked before persisted-state reads; the three-value disposition list is exact; no reason allow-list is invented | PASS |
| D-3: slot is locked first; missing slot raises class-23 integrity violation | PASS |
| D-4: incident is locked second; missing, foreign-slot or missing ENTERED event raises class-23 integrity violation | PASS |
| D-5: projection is checked against the latest slot event; contradictory or unknown state/history raises class 23 | PASS |
| D-6: no active/current hold returns the single accepted business-refusal code; self-contradictory held history raises class 23 | PASS |
| D-7: one RELEASED event is appended and slot is projected OPEN in the caller transaction | PASS |
| Result fields: P0 result_code only; both non-P0 results set incident_id and leave other fields NULL | PASS |
| No generation mutation, incident-row mutation, transaction control, catch-all, new schema object or grant | PASS |
| Existing SECURITY DEFINER/search_path/writer-context configuration and signature | PASS |

Specific observations:
- The SQL's single release-event INSERT carries all four required release payload fields and uses `v_last_seq + 1`; the subsequent slot projection update sets OPEN. The function then returns the accepted success result.
- The active-hold refusal occurs before any write. The self-contradictory-history check is reached only when the supplied incident is the latest ENTERED incident of a held slot, matching the accepted case distinction.
- The slot row lock precedes both incident locking and all event-history reads that determine the outcome. This is the intended serialization structure for F5/F6 calls, but it is not runtime concurrency proof.
- No second P0 check, F4 R1–R9 result code, reason allow-list, schema/grant change, or unrelated writer change was found.

## 3. NULL identifier interpretation

Claude asks whether NULL `p_artifact_key` and NULL `p_incident_id` should be treated as 22023 or 23000.

**Review conclusion: the current 23000 behavior is consistent with the accepted contract; no Owner decision is required to accept R61 on this point.**

DL-069's D-2 invocation-only required-argument list names exactly the four resolution arguments: `p_resolution_reason`, `p_resolution_disposition`, `p_authority_ref` and `p_actor_ref`. It does not name either identifier. D-3 classifies a missing slot as a persisted-entity integrity violation (23000), and D-4 does the same for a missing incident (23000). With a NULL key/ID, the respective equality lookup finds no persisted row and follows the already-defined missing-entity branch. DL-066 does not permit inventing a new 22023 classification unless the invalid-argument case is named by the applicable writer contract. The source therefore follows the accepted D-3/D-4 boundary rather than adding an unapproved D-2 rule.

This conclusion is limited to the exact DL-069 contract. If a future contract revision explicitly classifies NULL identifiers as malformed invocation arguments, the implementation and tests must be updated under that separate decision.

## 4. Static tests and reported execution

The new test file contains 24 test functions. Its checks strip SQL line comments and inspect source-level properties including signature/configuration, P0 ordering, argument checks, lock order, SQLSTATE mapping, projection/history branches, result fields, write scope and concurrency-relevant source ordering.

Claude reports:
- baseline suite: 53 passed, exit 0;
- same suite plus the new F6 file: 77 passed (53 + 24), exit 0;
- focused F6 file: 24 passed;
- 12 temporary source mutations each caused at least one test failure, with the original source restored and its committed blob hash matching.

These results are recorded as **CLAUDE-REPORTED, NOT INDEPENDENTLY RERUN**. The static suite cannot establish PL/pgSQL parse validity, runtime behavior, trigger/deferred-constraint interaction, actual ACL behavior, transaction rollback behavior or concurrency outcomes. It is correctly labelled source-level only and does not claim otherwise.

## 5. NULL / type-boundary and remaining limitations

- PostgreSQL type/domain input checks occur before function entry and are not bypassed. The body does not invent a resolution-reason allow-list or cast around the declared domains.
- Runtime verification remains absent by task design. In particular, actual class-23/22023 SQLSTATEs, deferred slot-state guard interaction, SECURITY DEFINER owner/ACL behavior and all concurrency cases remain NOT VERIFIED.
- The existing EXECUTE grant to `rss_conflict_operator` is referenced from the accepted contract but was not re-verified in a live catalog.
- The task report notes that a few very long staged-diff lines were truncated in Claude's pre-commit display. The complete current SQL, test and report contents were fetched and reviewed for this independent review; this reduces but does not erase the process deviation in the original commit record.
- No independent pytest or PostgreSQL run was performed for this review.

## 6. Verdict and next step

**PASS WITH LIMITATIONS.** No blocking contract or source-level defect was found in the F6 implementation. R61 is suitable to proceed to the next separately authorized verification stage, but this verdict is not a claim that F6 has been parsed or executed by PostgreSQL, that its runtime behavior is verified, or that its concurrency and ACL behavior is proven.

The next useful step is a narrowly scoped PostgreSQL/Lab verification of F6 against the existing persistent V3-only cluster/database, using synthetic data and the exact DL-069 source, with the full accepted case matrix and two-session slot-lock/concurrency cases. **That work requires separate explicit Owner authorization and a separate task**; R61 and DL-069 do not grant it. Do not start it until authorized.

No Production approval, rollout, deployment, V2 activity, guarded-data access, sudo/root or privileged operation is authorized by this review.
