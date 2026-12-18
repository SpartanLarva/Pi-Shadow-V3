# PARALLEL-REVIEW-001 — Completion report

**Task ID:** PARALLEL-REVIEW-001
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-18

## Interpretation notes

- The task says "Do not commit, push, merge, or modify other branches" and "return findings in the task response". The Owner then explicitly authorized (2026-12-18 07:08 Europe/Sofia) placing this report in Channel B on a NEW branch `handoff/PARALLEL-REVIEW-001-report` created from `bf1a1d6`, pushed alone. No other branch, `main`, or existing document is touched. The integrated report was first delivered in chat; this file is the same content, condensed.
- Deviation 1: Lane C independent verification of the systemd man-page excerpts is `NOT VERIFIED` (man pages are on the Lab host; host operations are forbidden by the task).
- Deviation 2: one WebFetch of the public upstream `systemd.unit` page was made (not a host/source/runtime operation, but outside the "local excerpts" list). Result is `DERIVED` (summarizing tool), not cited as evidence, used for no PASS decision.
- All three lanes were executed sequentially by one executor; this is not isolated parallel review (see §5).

## 1. Execution summary

- Lanes A and B complete. Lane C partial (see Deviation 1).
- Programmatic checks on repo copies: Brief Draft 0.3 §2 source rows S-A…S-P match SHA-256 and byte size 16/16. Four line-count differences (S-H, S-J, S-K, S-L) are explained by missing final newline plus the inventory convention; not a finding. Readiness Matrix rows equal Brief §6 (7/7); Dependency Graph equals Brief §7.
- Evidence classes: SOURCE-VERIFIED, DERIVED, INFERRED, OPEN, NOT PROVEN, NOT VERIFIED.

## 2. Lane A — reuse mapping against C1/C2/C3 and Coordinator lifecycle

Pointer followed: Master R10.25 §3.1 (thread "Existing Infrastructure Reuse Assessment → Reuse Mapping"; its "Latest mapping artifact: Draft 0.3 / Next task: Draft 0.4" text is historical, superseded by the R10.15, R10.16 and R10.20 pointer paragraphs in the same section).
Sources: Mapping Draft 0.4 (`R10.13/…REUSE_MAPPING_DRAFT_04.md`, SHA-256 `c2562d8d82676a53f5ca191093c4ab35a233674a1fab3841ccadd866c9c04787`) §4–§7; Owner Decision Review Draft 0.6 §2 and "Evidence bound"; Global Non-Reuse Audit Closeout Record Draft 0.1 (`R10.20`) §1–§4.

| Requirement | Capability | Evidence class | Reuse status | Source | Limitation |
|---|---|---|---|---|---|
| C1 | V2 dashboard API | SOURCE-VERIFIED (reported snapshot 2026-12-14) | Not reusable (`INCOMPATIBLE`) | Mapping 0.4 §5.4, §7.1 | No authentication indicators; effective protection NOT VERIFIED |
| C1 | V2 queues as intake | SOURCE-VERIFIED | Not reusable (`MISSING` as intake) | §7.1 | No requester identity |
| C1 | V3 `prepare`, `registry_contract`, `access_policy.decide` | SOURCE-VERIFIED (bounded to V3 HEAD `d0f4d158…`) | With constraints (`ADAPTABLE`) | §7.1; Review 0.6 §2 | No production caller; do not authenticate requester |
| C1 | Kernel peer credentials, D-Bus EXTERNAL | DERIVED | With constraints (`PLATFORM ONLY`) | §6, §7.1 | No receiver/principal/policy selected |
| C1 | Trusted intake as a whole | SOURCE-VERIFIED absence, bounded | Unknown / not evidenced (`MINIMAL V3 CAPABILITY REQUIRED`) | Review 0.6 §2 | 32 `loader.load*()` sites are data reads; not host-wide |
| C2 | V2 queue ID / `claimed_by` / `attempt_count` | SOURCE-VERIFIED; at-least-once side-effect risk INFERRED | Not reusable as attempt identity | §7.2 | Re-claim can repeat external effects |
| C2 | V2 PostgreSQL queue tables as pending-attempt store | INFERRED | Not reusable for this role | §5.2, §7.2 | Would be a second durable store; UID-Pool Draft 0.3 §4 constraint UNRESOLVED for Owner |
| C2 | UID-pool lease record as anchor | NOT PROVEN | Unknown (conditional permission only) | §7.2 | No existing producer assumed |
| C2 | Production `launch_id` generator / helper-only caller | NOT PROVEN | Unknown / not evidenced | Closeout §1, §3, §4 | Audit CLOSED — NOT PROVEN; 6-condition proof obligation OPEN |
| C3 | V2 UID authority | SOURCE-VERIFIED (in scope) | Not reusable (`MISSING`) | §7.3 | — |
| C3 | `DynamicUser=`, subuid/subgid | NOT VERIFIED | Unknown | §6, §7.3 | Static pool vs `DynamicUser` OPEN |
| C3 | Ledger launch lease | SOURCE-VERIFIED | Not reusable for C3 | Review 0.6 §2 | Time-bounded experiment lease, not a UID lease |
| Coordinator | systemd `Restart=`, timers | SOURCE-VERIFIED (`NRestarts=0`, not exercised) | With constraints (`PLATFORM ONLY`) | §6, §7.4 | Not reconciliation |
| Coordinator | V2 heartbeat, queue lifecycle, expiry/re-claim | SOURCE-VERIFIED | Not adopted (no import; no defect finding) | §5.3, §7.4 | DB runtime behavior not exercised |
| Coordinator | Ledger `recover_uncertain()` | NOT VERIFIED | Unknown | §7.4 | Untracked code; no production caller; trigger/procedure OPEN, NOT AUTHORIZED |
| Coordinator | C4 discovery, C6/RD reconciliation, C10 pre-append serialization, C11 fail-closed rules | SOURCE-VERIFIED absence, bounded | Unknown / not evidenced | Review 0.6 §2 | C10 race is a source-based inference, not observed |
| Data | V2 collectors, PostgreSQL schema | NOT VERIFIED | Unknown | §5.1, §5.2 | No DB query, no data-quality evidence; Owner-reported only |

Blocking gaps (for D-02.B): production generator/caller; UID-pool anchor and producer; Lab systemd method invocation and authorization; Mapping Feasibility Draft 0.4 open items (prefix/suffix, encoding, parser/rejection, enforcement point, unit mechanism).
Independently investigable (documentary): collector enumeration; second-store question for C2 (Owner); Access Ledger classification discrepancy (Mapping 0.4 §7.2).
Dependencies: C2 depends on C3 if the lease record is the anchor; C1 and C3 are independent in the documents.

Observations:
- Mapping 0.4 (V2/OS snapshot dated 2026-12-14) and Review 0.6 (V3 repository audit, 151 files, HEAD `d0f4d158…`) have different, bounded scopes; neither is a host-wide absence claim.
- Tension (UNKNOWN, not resolved): Master §3.1 records the Owner statement that V3 has no implementation beyond documentation, while Mapping 0.4 and Review 0.6 describe untracked Ledger files and tests; Master states current state was not rechecked.
- V2 findings are used only as evidence about V2 assets, per Master R7.7 as quoted in Mapping 0.4 §2.

## 3. Lane B — consistency review

Scope: Topology Brief Draft 0.3 (SHA-256 `d24526ad…`), Decision-Readiness Matrix, Dependency Graph, Internal Review, against Master R10.25 §50, Current State R10.25 and the Owner KEEP OPEN record (R10.25).

| # | Severity | Location | Evidence | Consequence | Recommendation |
|---|---|---|---|---|---|
| B-1 | Low | Brief §7 diagram (line 186 row "D-01 … couples with … D-03") vs edge table (line 202) | Diagram merges D-02.A and D-02.C into the D-01 row, visually implying D-02.A→D-01; table says "D-02.A ↔ D-01: NO DEPENDENCY established" (DERIVED) | Diagram alone can be misread | Clarify in a future revision |
| B-2 | Low | Brief §7 diagram (line 180) vs edge table (lines 195–202) | Arrow from E1–E4 also reaches "D-02.A (READY; no upstream D-item)"; table lists E1–E4 → D-02.B only (DERIVED) | Same | Same |
| B-3 | Low | Brief §5.3 (line 119) | "Single blocking evidence gap" in a line that also lists three other technical dependencies; Closeout §3–§4 gives one missing source but six proof-obligation conditions (DERIVED) | Possible over-simplification | Reword as "single missing source" |
| B-4 | Info | Brief lines 159–160, §8; matrix D-02.A row | R10.24 text shows D-02.A READY / record PENDING / §8 as owner agenda; superseded by R10.25 record §7, Master §50.3 and Current State R10.25 line 54, with no marker inside the R10.24 files | Consistent as historical baseline; risk only for extracts read alone | None; cite R10.25 when quoting extracts |

No finding on statuses: R10.25 records preserve D-02.A and D-01 as KEEP OPEN (OWNER-ACCEPTED as deferral, not awaiting an Owner response); D-02.B, D-02.C, D-03 remain OPEN / not ready; `ExecStartPre=!` NOT ADOPTED; audit `CLOSED — NOT PROVEN`. Internal Review is correctly labeled internal, not independent.

## 4. Lane C — evidence matrix for the systemd 259.5 supplement

Subject: `R10.17/PHASE_1C_0_E2_D04_SYSTEMD_259_5_LOCAL_DOCUMENTATION_EVIDENCE_SUPPLEMENT_DRAFT_03.md` (DRAFT 0.3, NOT APPROVED, NOT AUTHORIZED). All claims are executor-reported (2026-12-15), not independent. Cited man pages: `systemd.unit(5)` (SHA-256 `33c6ff4f…`), `systemd-escape(1)` (SHA-256 `d6e656a2…`), not in the repository; excerpt verification: NOT VERIFIED.

| # | Claim | Support level | Safe wording | Consequence |
|---|---|---|---|---|
| 1 | Valid prefix characters | Documented behavior; CONFIRMED per supplement §4 | "Per the 259.5 man page …" | Citable as documented |
| 2 | Max total length 255 | Documented; CONFIRMED | Same | Same |
| 3 | Supported suffixes | Documented; CONFIRMED | Same | Same |
| 4 | Template `@` structure | Documented; CONFIRMED for structure | Instance-name character rules are NOT DOCUMENTED | No instance-name rule may be derived |
| 5 | Template fallback | Documented; CONFIRMED | Example `getty@tty3.service` → `getty@.service` | Says nothing on duplicate activation |
| 6 | String escaping | Documented; CONFIRMED with caveat | `\x2d` is an excerpt example; general `\xNN` is explanatory notation; no dedicated rule for `-` | Reversibility of systemd escaping is not the V3 mapping |
| 7 | `--unescape`, `--mangle`, `--path` | Documented; CONFIRMED | Tool description only | Not an adopted mechanism |
| 8 | Upstream 259.6/262 comparison (§5) | DERIVED (semantic only; upstream read via summarizing tool) | Do not present as SOURCE-VERIFIED | No basis for claims about newer versions |
| 9 | Limitations (§6) | Case sensitivity NOT DOCUMENTED; instance-name rules NOT DOCUMENTED; duplicate activation NOT VERIFIED; upstream "Since v261" unresolved | Keep as open | Not to be dropped |
| 10 | Status (§7, §9) | DRAFT / NOT APPROVED / NOT AUTHORIZED | — | No correction needed |

Level separation: upstream capability and documented behavior = claims 1–7 only; possible design option = unit-name mapping (Alternative 1 + Reading X, OWNER-ACCEPTED naming policy only); adopted mechanism = none; `ExecStartPre=!` NOT ADOPTED (recorded in Brief and R10.25 record, not in the supplement).
Disclosed upstream lookup (DERIVED, not relied on): page header "systemd 263"; the unit-name paragraphs carry no "Since" notes; v261 appears at `CollectMode=`. This does not close the open "Since v261" question. Installed 259.5 is older than 263 (version-skew risk, documentary).

## 5. Cross-lane integration

- Contradictions between lanes: none. B-3 and Lane A agree on one missing source versus a multi-condition proof obligation.
- Shared assumptions: bounded audit scopes (V3 HEAD `d0f4d158…`, V2 HEAD `e56bcb22…`); "V3 has no implementation" is not rechecked; all lanes read the same tracked baseline files.
- Independence: Lanes A and C independent by source. Lane B shares primary sources with A (Master R10.25, Review 0.6, Closeout). All lanes were run sequentially by one executor, so this is not isolated parallel review.
- Required serialization: none for this task. Brief corrections (B-1…B-3), if wanted, precede any new Owner agenda; recommendation, not a gate.
- Progress: documentary only. No runtime, implementation, production or economic progress.

## 6. PASS/FAIL against §6 and §7

§6: all lanes returned findings or no-finding results — PASS (Lane C with NOT VERIFIED qualification); traceable sources and classes — PASS; no prohibited scope crossed — PASS with disclosure of the single upstream lookup; no accepted decision, gate or authorization changed — PASS; independence and serialization recorded — PASS; documentary vs technical progress distinguished — PASS; no blocker claimed removed — PASS.
§7: "authoritative source cannot be verified" was triggered for Lane C only (man pages unavailable without host access); other lanes not blocked. Evidence needed to resume Lane C: SHA-verified copies of the two man pages in the repository, or a separately authorized read-only Lab task. No other stop criterion triggered.

## 7. Blockers remaining

Unchanged. Independent verification of the man-page excerpts; production `launch_id` generator and caller; UID-pool anchor and producer; Lab systemd invocation and authorization evidence; Mapping Feasibility Draft 0.4 open items. Statuses preserved: G0, G0-VAL-E2, E2-D04 OPEN; D-02.A/D-01 KEEP OPEN; D-02.B/C and D-03 OPEN; D6.6b NOT APPROVED; implementation NOT AUTHORIZED; production NOT APPROVED.

## 8. Next recommended task

One bounded documentary task: Topology Brief Draft 0.4 correcting only the §7 diagram (B-1, B-2) and the §5.3 wording (B-3), preserving Draft 0.3 and all statuses. Alternatively NONE if B-1…B-3 are accepted as Low with no action.

## 9. Scope attestation

No change to `main`, any existing branch, any existing document, or `history/`. No host, runtime, systemd, database, Ledger, journal or permission operation; no tests or builds; no repetition of the closed global non-reuse audit; no invented generator, caller, producer or persistence. One public web lookup, disclosed above. No runtime, implementation, production or economic progress is claimed.

## Commit SHA

This report is committed on its own on branch `handoff/PARALLEL-REVIEW-001-report` (parent `bf1a1d6cbba53e52ce734c9be6858b695c1cb55c`); a report cannot contain its own commit SHA, so the SHA is stated in the task response.
