# V3-RESEARCH-ARCH-001-R3 — Independent review

**Review status:** COMPLETE  
**Verdict:** **PASS WITH LIMITATIONS — one narrow consistency correction is required before Draft 04 is ready for Owner decisions.**  
**Reviewed source:** `SpartanLarva/Pi-Shadow-V3`, branch `task/V3-RESEARCH-ARCH-001-R3-online-assumptions-lineage`, commit `313553e30ad01b0bff17309c9d2b340b42db2eb9`.  
**Parent/source checkpoint:** `351f01ac2f97282c08897fe1a685aff727685131`.  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R3-independent-review`, based directly on the reviewed R3 commit.

## 1. Scope and method

This is a documentation and evidence review of the R3 task, Draft 04 and R3 completion report. It does not approve the proposed architecture or any inferential, data-access, persistence, scheduling, budget, risk or production decision.

The review used only repository material already available in the R3 branch and the previously recorded R2 review. No external retrieval, web search, market data, guarded data, Lab, database, runtime, exchange or Production access was performed. No code or tests were run.

## 2. Repository and diff verification

GitHub comparison of `351f01ac2f97282c08897fe1a685aff727685131` to `313553e30ad01b0bff17309c9d2b340b42db2eb9` reports:

- exactly one commit ahead, zero behind;
- exactly two added files and no modified or deleted files:
  - `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md` — 430 additions;
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R3-REPORT.md` — 82 additions.
- Drafts 01–03 and earlier reports are unchanged by this R3 completion commit.

The live refs were independently read:
- R3 task branch: `313553e30ad01b0bff17309c9d2b340b42db2eb9`;
- `development/v3-build`: `53e63f9bfcfd5bea0061885a1238e953abba37ad`;
- `main`: `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.

The two development branches remain unchanged at the reported refs.

## 3. Review of required corrections

### R3-01 — Fisher assumptions

**Accepted.** Draft 04 §4.4.1–§4.4.2 states conditional super-uniformity relative to a stated filtration, conditional PRDS and relaxed monotonicity as the theorem assumptions. It does not define “local” without the paper. It distinguishes the reported planning-ahead construction from the theorem assumptions and retains the fixed-time limitation. The remaining exact filtration and stopping details are explicitly NOT VERIFIED. This is appropriately bounded by the R3 task, which prohibited further retrieval.

### R3-02 — arbitrary-dependence results

**Accepted.** Draft 04 §4.4.2–§4.4.3 separates Holm/T-FWER, harmonic-corrected LOND/T-FDR and e-value results. It removes the false “only procedure” statement and does not conflate their targets or operational structure.

### R3-03 — S7 selection versus theorem assumptions

**Partially accepted; one material internal inconsistency remains.**

Draft 04 §4.4.4 makes the important distinction between threshold adaptivity and selecting the next hypothesis. Its per-procedure table correctly leaves several selection scopes NOT VERIFIED or NOT PROVEN, including:
- ADDIS's exact indicator set;
- the hypothesis-selection scope of harmonic-corrected LOND;
- full-terminal-outcome selection (S7-b) for the online families;
- the exact filtration and batch scope for Fisher's conditions.

However, the conclusion immediately below the table says that if an online family **P2a/P2b** is selected, S7-a is permitted generally. That conclusion is broader than the table supports: P2a includes ADDIS, whose exact indicator set is NOT VERIFIED, and P2b is harmonic-corrected LOND, whose selection scope is also NOT VERIFIED. A NOT VERIFIED row cannot support a blanket permission.

There is a second manifestation of the same inconsistency in §4.6: it says S7 may use prior terminal outcomes through a declared rule and that this is allowed under **P1/P2** because later confirmation data are fresh and levels are fixed. This conflicts with §4.4.4's S7-b NOT PROVEN boundary for online procedures and with its explicit statement that fresh data do not replace theorem assumptions.

**Required narrow correction:** make §4.4.4's consequence procedure-specific. Do not grant S7-a to a method whose selection/indicator scope is marked NOT VERIFIED. Keep the P2b selection scope NOT VERIFIED unless the existing repository material actually establishes it. Align §4.6 so it does not grant blanket P2 permission to use terminal outcomes: for online methods, permit only the exact information supported by that method's recorded theorem assumptions; leave the rest NOT VERIFIED/NOT PROVEN. P1 may retain S7-b only under its stated conditional-validity premise. No external retrieval is authorized or needed for this correction; if the repository material cannot resolve a method's scope, preserve the restriction rather than guessing.

This is a documentation consistency correction, not a request to choose a procedure or to change the Owner-reserved S7 policy.

### R3-04 — C9 and I-5 overlap classes

**Accepted with limitations.** Draft 04 §4.5, §5.2, §5.5 and A-13 distinguish:
- outcome-bearing observations, with disjointness and purge rules;
- declared point-in-time lookback inputs, with bounded and recorded overlap;
- selection-influencing data, which may not become confirmation OUTCOME slots.

C9a–C9c and A-13 provide corresponding manifest/range and perturbation checks. The draft correctly leaves realised discovery-return lookbacks, prior-window consumption, month alignment, and loaded-but-unused sub-month bytes unresolved or Owner-reserved. The proposed rules are not yet executable evidence; no code or tests were authorized or run.

### R3-05 — retrieval deviation

**Accepted.** Draft 04 §13 records the R2 public-literature retrieval as a procedural deviation and leaves acceptance Owner-reserved. The R3 report states no external retrieval occurred in R3. This review also made no external retrieval. The Owner's disposition remains outstanding; this review does not accept or reject it.

## 4. Report accuracy and limitations

The R3 completion report is consistent with the inspected diff and Draft 04 on the two-file scope, source ref, no-test status, no external retrieval in R3, self-correction on Fisher, and unresolved evidence.

The report's status **COMPLETE** accurately describes Claude's completion of the requested file changes. It does not mean all acceptance criteria have passed independent review: the S7 permission inconsistency above remains.

No test results are claimed. No code, data, guarded access, Lab, database, exchange, runtime, registration, access-log, access-control or Production action was performed in this review.

## 5. Disposition and next action

**R3 is accepted with limitations as a completed implementation of its documentation task, but Draft 04 is not yet ready to be presented as internally consistent for Owner decisions.**

The next bounded task should be a documentation-only R4:
1. correct the P2a/P2b S7-a blanket permission against the per-method table;
2. align §4.6 with §4.4.4, explicitly preserving NOT VERIFIED/NOT PROVEN where the cited repository material does not establish a selection scope;
3. preserve Drafts 01–04 unchanged and add only a new Draft 05 and R4 report;
4. perform no external retrieval, code, tests, data or runtime access.

After R4 is independently reviewed, present the genuinely Owner-reserved decisions in Draft 05, including the unresolved disposition of the R2 retrieval deviation and the DL-029 discrepancy. No implementation or guarded-data access is implied.

**No architecture, statistical procedure, inferential target, alpha/q, window plan, persistence, access-control, scheduler, budget, risk or production decision is approved by this review.**
