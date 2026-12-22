# V3-RESEARCH-ARCH-001-R4 — Independent review

**Review status:** COMPLETE  
**Verdict:** **PASS WITH LIMITATIONS — one narrow evidence-label correction remains before Draft 05 is internally consistent.**  
**Reviewed source:** `SpartanLarva/Pi-Shadow-V3`, branch `task/V3-RESEARCH-ARCH-001-R4-s7-selection-consistency`, commit `ffe7a23b70d4b8ff3feaa139724cb458baa3e65d`.  
**Parent/source checkpoint:** `d24253357821e6aabb6ea02fcca3ad8b3bc4ff7c`.  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R4-independent-review`, based directly on the reviewed R4 commit.

## 1. Scope and method

This is a documentation and evidence review of the R4 task, Draft 05 and R4 completion report. It does not approve the proposed architecture or any inferential, data-access, persistence, scheduling, budget, risk or production decision.

The review used only repository material already available in the R4 branch and the prior R2/R3 reviews. No external retrieval, web search, market data, guarded data, Lab, database, runtime, exchange or Production access was performed. No code or tests were run.

## 2. Repository and diff verification

GitHub comparison of `d24253357821e6aabb6ea02fcca3ad8b3bc4ff7c` to `ffe7a23b70d4b8ff3feaa139724cb458baa3e65d` reports:
- exactly one commit ahead, zero behind;
- exactly two added files and no modified or deleted files:
  - `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_05.md` — 454 additions;
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R4-REPORT.md` — 73 additions.
- The task branch ref resolves to `ffe7a23b70d4b8ff3feaa139724cb458baa3e65d`.
- `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- `main` remains `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.

Drafts 01–04 and the R3 report are not modified by the R4 completion commit.

## 3. Review of the required correction

### R4-01 — Procedure-specific S7-a and alignment with §4.6

**Substantially accepted.** Draft 05 removes the blanket P2a/P2b S7-a permission. It distinguishes method rows, leaves LORD++, SAFFRON, ADDIS, Fisher and harmonic-corrected LOND as NOT VERIFIED, leaves S7-b NOT PROVEN for online methods, distinguishes e-LOND, and aligns §4.6 with those limits. P1 retains S7-b only under the explicit conditional-validity premise, marked NOT PROVEN. P3 has no confirmatory feedback. The document explicitly says it grants no permission and leaves the S7 policy OWNER-RESERVED.

**R4-F01 — LORD S7-a status is internally inconsistent with the evidence description.**

In §4.4.4 the LORD row says:
- the R2 review's description of JM18 is **not specific to LORD**;
- LORD's selection scope is **NOT VERIFIED** beyond that.

But the same row labels LORD's S7-a status **RECORDED-DISCUSSED** “as for LOND; previous rejection decisions only”. The R2 review's recorded statement is paper-level: JM18 discusses hypotheses chosen based on previous decisions and describes threshold functions in terms of prior rejection decisions. The repository material does not map that discussion specifically to the LORD theorem. The draft itself correctly acknowledges this gap in the LORD row's middle column, but then partially transfers LOND's label to LORD in the S7-a column.

This is not a permission grant in the surrounding text, but it is a contradictory evidence label and risks being read as method-specific support where the same row says that support is not established.

**Required narrow correction:** change LORD's S7-a status to **NOT VERIFIED**, matching its recorded-material description. Keep LOND's status as RECORDED-DISCUSSED only if the R2 review's recorded discussion is accurately represented; retain the explicit statement that this is not a verified theorem scope and grants no permission. Do not infer LORD support from a paper-level discussion. If existing repository evidence cannot resolve this, retain NOT VERIFIED. No external retrieval is authorized or needed.

This is an evidence-label correction, not a request to choose a procedure or change Owner-reserved S7 policy.

## 4. Report accuracy and limitations

The R4 report is consistent with the inspected diff and Draft 05 on:
- the two-file scope;
- no external retrieval in R4;
- no code or tests run;
- no market, guarded, Lab, database, exchange, runtime or Production access;
- no inferential or policy decisions selected;
- the reported additional LORD++ cross-paper attribution correction.

The report's status **COMPLETE** accurately describes completion of Claude's assigned file changes. It does not mean all acceptance criteria have passed independent review: R4-F01 remains.

The report mentions a remaining hook `maxsplit` DeprecationWarning. It is unrelated to this documentation task and remains outside scope; do not open a parallel thread for it.

## 5. Disposition and next action

**R4 is accepted with limitations as a completed documentation task. Draft 05 is not yet fully internally consistent in the LORD S7-a evidence label.**

The next bounded task should be documentation-only R5:
1. change the LORD S7-a label to NOT VERIFIED;
2. preserve LOND's RECORDED-DISCUSSED status only as a paper-level recorded discussion, explicitly not a verified theorem scope;
3. keep the consequences and §4.6 restrictive and aligned;
4. preserve Drafts 01–05 unchanged and add only Draft 06 plus an R5 report;
5. perform no external retrieval, code, tests, data or runtime access.

After R5 is independently reviewed, present the genuinely Owner-reserved decisions in the latest draft, including the S7 policy, the R2 retrieval-deviation disposition and the DL-029 discrepancy. No implementation or guarded-data access is implied.

**No architecture, statistical procedure, inferential target, alpha/q, window plan, persistence, access-control, scheduler, budget, risk or production decision is approved by this review.**
