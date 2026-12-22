# V3-RESEARCH-ARCH-001-R3 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R3
**Execution status:** COMPLETE
**Date:** 2026-12-22

## Interpretation notes

- The Owner message contained only the task title; the task text and the R2 review were read from the repository (`handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R3_*` on the task branch; `reviews/V3-RESEARCH-ARCH-001-R2-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R2-independent-review`, commit `8a20cd0d08fcfc107d44fa1a68c2327d72cb7ebb`, read with `git show`, not merged).
- **No external retrieval was made in R3** (no web fetch or search, no other network or service access). The only network operations were `git fetch`, `git ls-remote` and `git push` against the project repository. Where the material in the repository (Draft 03, the R2 report, the R2 review) did not settle a statement, the draft marks it **NOT VERIFIED** and keeps it bounded.
- Consequence: Draft 04 does not define Fisher's "local" at all (its exact meaning is NOT VERIFIED without the paper), and it does not state which indicator sets the cited online theorems allow beyond what is recorded in the repository material.
- No inferential target, procedure, alpha/q, window plan (including month alignment), persistence mechanism, access-control decision, scheduler, budget or retrieval policy was chosen.

## Changes made

Two new documents; Drafts 01–03 and all earlier reports are unchanged:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md` (PROPOSED / NOT APPROVED; §0.A lists each change from Draft 03)
- this report

## Changed file paths

```
A  architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R3-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA. Both files are in one documentation commit on `task/V3-RESEARCH-ARCH-001-R3-online-assumptions-lineage`; the SHA is given in the Owner message and by `git log -1` on the branch.

## Source ref

Branch `task/V3-RESEARCH-ARCH-001-R3-online-assumptions-lineage`, commit `351f01ac2f97282c08897fe1a685aff727685131` (`git rev-parse HEAD` before inspection); `d7b699b098da5a9bb4fac7b59201f8577dbe4fa6` is an ancestor (`git merge-base --is-ancestor`). `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` and `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` were not touched.

## Disposition of the five required corrections

| # | Correction | Where in Draft 04 | Result |
|---|---|---|---|
| 1 | Fisher description | §4.4.1 (Fisher row), §4.4.2 (Fisher bullet) | Theorem assumptions now stated as conditional super-uniformity relative to a stated filtration + conditional PRDS + relaxed monotonicity; the fixed-time nature of the FDR statement and the limit on adaptive stopping are kept; "local" is not defined; the planning-ahead construction is presented separately as one sufficient route to conditional super-uniformity (as reported in the R2 review), not as the theorem's dependence assumption. The detail of that construction is NOT VERIFIED beyond the review's description. |
| 2 | Arbitrary-dependence contradiction | §4.4.2 (arbitrary-dependence bullet), §4.4.3 bullet 2, P1 and P2b rows | "Only procedure" removed. Three separate results are distinguished: Holm (T-FWER, one-shot within a fixed family), harmonic-corrected LOND (T-FDR, sequential, conservative), e-BH/e-LOND (e-values, not p-values). Targets and operational assumptions are stated as different. |
| 3 | S7 selection mapped to theorem scope | new §4.4.4 | Threshold adaptivity separated from hypothesis selection; a per-procedure table says what the recorded statement lets set the threshold and what is supported for selection; S7 is bounded into S7-a (prior rejection and, for SAFFRON, candidacy indicators) and S7-b (full terminal outcomes); S7-b is NOT PROVEN for the online families; P1 admits S7-b only under the validity premise, which is not established; fresh data is stated not to replace theorem assumptions; one possible proof route is labelled INFERENCE / NOT PROVEN. |
| 4 | C9 versus I-5 | §4.5 I-5, §5.2 (manifest roles), §5.5 C9a–C9c, §8 A-13 | Three overlap classes: outcome-bearing observations (disjoint, with purge), declared lookback inputs (allowed overlap if declared and point-in-time), selection-influencing data (must not be a confirmation OUTCOME). Each has a checker; no-peeking, no-reuse and the embargo are unchanged. Open items kept OWNER-RESERVED / NOT PROVEN: month alignment of windows, `burned_windows`, use of realised-return quantities from discovery slots as confirmation covariates. |
| 5 | Retrieval deviation | §13, §0.A, §10 item 3c | Recorded as a procedural deviation; acceptance OWNER-RESERVED; not described as authorised. No retrieval in R3. |

## Source material used

Only repository material: Draft 03, the R2 report, the R2 independent review, the R3 task file, and (for the purge and lookback points) the source lines already checked in earlier tasks. The additional source facts used in R3 were re-read from the repository: `protocols/exp0002_events.py` line 12 (`END`, with the comment that the exit slot must be before the window end) supports the purge rule in §4.5; `data_contract/loader.py` reads whole monthly files (`load` iterates the requested months), which is why file-level disjointness and the "loaded but unused" issue arise.

## Self-correction

The Fisher description in Draft 03 §4.4.2 (R2-F01) came from a retrieval-tool summary that I adopted without marking it as an unverified paraphrase. The R2 review found it imprecise. In R3 I did not attempt to repair it by retrieval; I replaced it with the review's formulation and marked the remaining detail NOT VERIFIED.

## Commands actually run

`git fetch`, `git ls-remote`, `git checkout -B`, `git show` (R2 review file), `git merge-base --is-ancestor`, `grep`/`sed` on Draft 03 to locate passages, a Python script (kept outside the repository) that produced Draft 04 from Draft 03 with the replacements above, a privacy scan, then commit and push of the task branch. No project code was executed.

## Tests and their actual results

**Not run.** No tests, collectors, protocols or scripts were executed.

## Evidence

Draft 04 §0.A, §4.4.1–§4.4.4, §4.5, §5.2, §5.5, §8 (A-13), §10, §11, §13; the table above. Privacy scan of both new files for private path prefixes and internal address patterns: result in the Owner message; the files use placeholders only.

## Discovered defects

- The Draft 03 Fisher wording and the "only procedure" sentence (both accepted as defects by the R2 review) are corrected in Draft 04 without editing Draft 03.
- Draft 03 §4.5 I-5 and C9 conflicted; resolved by the overlap classes.
- Still outstanding and out of scope: hook `maxsplit` DeprecationWarning, test ResourceWarnings, broken link in `CURRENT_STATE.md` line 16, DL-029 absent from `DECISION_LOG.md` (NOT VERIFIED).

## Outstanding risks

- Several statistical statements remain at the level recorded in the repository (theorem-level summaries); the exact filtration and indicator sets of each online theorem, the meaning of "local", batch handling and adaptive stopping are NOT VERIFIED and need a reviewer with the full texts.
- S7-b feedback is unsupported by the recorded online results; if the Owner wants it, P1 or a new proof is needed.
- The lookback rule's effect on conditional validity (realised discovery outcomes as covariates) is NOT PROVEN.
- Sub-month windows cannot be certified free of loaded-but-unused confirmation bytes.

## Recommended next step

ChatGPT independent review of Draft 04. Then the Owner decisions in Draft 04 §10 (target, procedure, permitted S7 feedback class, window plan and alignment, persistence, access control) and the disposition of the retrieval deviation (§13), plus the DL-029 reconciliation. No implementation task is implied.

*Execution statement: no code or tests run; no market data, guarded months or binary artifacts accessed; no Lab, database, exchange, runtime or Production access; no external retrieval of any kind in this task; no registration, access-log or access-control change.*
