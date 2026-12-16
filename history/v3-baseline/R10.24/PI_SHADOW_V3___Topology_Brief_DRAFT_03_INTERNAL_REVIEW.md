# Production Deployment-Topology Decision Brief Draft 0.3 — Internal review (one cycle)

Reviewer: executor/challenger (Claude), single complete cycle. This is an internal review, not an independent or external audit. Subject: `PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md`, SHA-256 `d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed`, 36437 bytes, 245 lines (LF, final newline).

## Checks performed
1. Every cited source hash re-computed on Lab and compared with the inventory (16/16 equal).
2. Section locators in Contract 2.4, Proposal 0.8, Draft 0.4 and Review 0.6 re-read against the sources (§§1, 2.1, 2.2, 3, 4, 6, 7, 9, 19, 24; Draft 0.4 §§3, 8, 9; Review 0.6 §§2–4).
3. Accepted-decision wording compared with Master R10.22/R10.23, Current State R10.23 §4 and Draft 0.4 §2.
4. Status vocabulary applied consistently (OWNER-ACCEPTED / SOURCE-VERIFIED / PROPOSED / OPEN / NOT PROVEN / NOT APPROVED / NOT AUTHORIZED).
5. Wrong Broker hash `…52e18e13066c…` searched: 0 occurrences. Placeholders `__`: none outside file names.

## Findings and disposition
| ID | Severity | Finding | Disposition |
|---|---|---|---|
| F-1 | Medium | A first draft stated that the helper must not use the leased UID because E2's `/proc` observation could see it as a target-UID process. No source states that rationale; it was an inference presented as fact. | CORRECTED: replaced with the Contract 2.4 §4.3 wording (collapses separation between pre-start observer/control context and worker identity). |
| F-2 | Low | A first draft cited "`ledger_v3.py` line 31" directly. Reading that line required a single-line read of an untracked research file during the review, which touches the area the closed audit forbids repeating. | CORRECTED: the brief now cites Mapping Draft 0.4 §3 R5 (which already records the expression) and does not rely on the executor's grep. The one-line read confirmed the cited text and is disclosed here; no search was repeated and nothing else in the repository was inspected. |
| F-3 | Low | `v3-research` row cited a rationale ("separately justified control role under HD-E2-09") not found as such. | CORRECTED: row now follows Proposal 0.8 §6 wording. |
| F-4 | Info | The R10.12 manifest lists six files (including Master R10.12), all OK; an earlier working note said five. | Brief states "all six files OK"; no source change. |
| F-5 | Info (accepted limitation) | All five phase-specific sources date from R10.12 (2026-12-13) and carry pre-Variant A reuse wording; they were not edited. The source-age caveat in §2 states the transition. A later reconciliation of those documents is a separate documentary task, not requested here. | PRESERVED; disclosed. |
| F-6 | Info (accepted limitation) | D-02.A readiness relies on Review Draft 0.6 (a PROPOSED / NOT APPROVED technical input) whose decision record is PENDING. The readiness statement means "can be put to the owner as framed", not "recommended". | PRESERVED; stated in §8. |
| F-7 | Info | The edge D-02.B → D-02.C is an inference (labelled) not a rule stated by any source. | LABELLED "DEPENDENCY (inference)" in §7. |
| F-8 | Info | Draft 0.2 is 284 lines (`wc -l`); an earlier working note said 285. | Brief and inventory use 284. |

No finding changes an accepted decision, gate or authorization. No unresolved defect remains within the document-only scope. A second cycle is not required under the two-agent agreement (no new evidence, no material contradiction, no genuine open defect).

## Boundary confirmation
No repository search, host-wide search, systemd, DB, Ledger, `/proc`, permission, test, build, commit or push operation was performed. Lab operations: reading and hashing files under `/tmp/Project`, writing new files under `/tmp/Project/R10.24`, and the one-line read disclosed in F-2.
