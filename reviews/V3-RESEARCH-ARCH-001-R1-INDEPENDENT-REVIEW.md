# V3-RESEARCH-ARCH-001-R1 — Independent Review

**Review status: PASS WITH LIMITATIONS — R1 materially addresses F-01…F-04, but Draft 02 requires a narrow revision before it is ready for Owner decisions.**

## 1. Scope and verification

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Reviewed task branch: `task/V3-RESEARCH-ARCH-001-R1-sequential-inference`.
- Reviewed commit: `d6b51920d56797d5680ff24640144cf3cbe2b4ab`.
- Source ref stated in R1: `12a3178b20c4f05e27ffb662ece17536fd010ab7`.
- R1 commit comparison: exactly one commit ahead of the source ref; exactly two added files:
  - `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md` (272 lines)
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md` (91 lines)
- Draft 01 and the original R1 task/report predecessors are unchanged by this commit.
- Current branch heads independently checked: `development/v3-build` = `53e63f9bfcfd5bea0061885a1238e953abba37ad`; `main` = `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. Neither branch was changed.
- Relevant source re-read at `development/v3-build`: `protocols/exp0002_primary.py`, `protocols/exp0002_events.py`, `protocols/exp0002_power_table.py`, `data_contract/loader.py`, and `registry/register_hypothesis.py`.
- The R1 task text and the full R1 report were checked against the deliverables and source.

## 2. Accepted corrections and findings

### F-01 — Adaptive multiplicity: substantially addressed, with statistical qualifications still required

**Accepted.** Draft 02 correctly rejects per-cycle Holm plus a cumulative counter as a program-level guarantee. Its P1 construction—pre-allocate cycle levels α_k before the confirmatory data for that cycle are read, apply Holm within each cycle, and require Σα_k ≤ α—is a valid global FWER argument by conditional within-cycle control plus the union bound, provided every true-null p-value is conditionally super-uniform given the complete pre-confirmation history and cycle specification. No independence between tests within a cycle is needed for Holm's Bonferroni-based strong FWER control.

The illustrative schedule α_k = α/[k(k+1)] is summable to α for k ≥ 1. The distinction between discovery-only S7 feedback and confirmatory feedback through a predeclared rule is useful and materially improves the proposal.

**R1-F01a — P2 must distinguish FDR from mFDR.** Draft 02 describes T-FDR as the expected false proportion “(or the modified ratio of expectations)” and lists P2 as T-FDR “(or mFDR)”. These are different inferential targets and do not have interchangeable guarantees. The cited online-testing literature distinguishes FDR from mFDR and gives different assumptions for their control. For example, the SAFFRON paper establishes mFDR under conditional super-uniformity, while its classical FDR guarantee requires stronger dependence conditions in the original result; later work extends guarantees to particular local-dependence structures, not arbitrary dependence. The Owner must not be asked to choose a nominal “FDR” target while the proposal leaves the actual error criterion ambiguous. Split T-FDR and T-mFDR and state the guarantee/assumptions separately.

**R1-F01b — P4 wording is too broad.** E-processes/e-values can provide optional-stopping-valid inference when the process satisfies the relevant validity conditions. That fact alone does not make arbitrary reuse of the same market observations valid across newly selected hypotheses, nor does it automatically solve cross-hypothesis adaptivity. Replace the blanket suggestion that P4 permits “window re-use” with a conditional statement: reuse is possible only for a specifically constructed and proved sequential design whose filtration, hypothesis-selection rule, and dependence structure cover that reuse. No such design exists in the inspected repository and none is proposed here.

**R1-F01c — simulation is diagnostic evidence, not a proof of p-value validity.** A-6/A-7 are useful empirical calibration and stress tests. A finite Monte Carlo experiment under selected synthetic generators cannot establish conditional super-uniformity under the unknown real-market null, and therefore cannot by itself establish the formal P1/P2 guarantee. State explicitly that passing simulation is necessary diagnostic evidence at most; the mathematical claim remains conditional on a justified p-value construction/validity argument. Failed calibration is a stop condition. The existing EXP-0002 bootstrap p-value remains NOT PROVEN valid, as Draft 02 already acknowledges.

Relevant literature checked:
- Ramdas et al., *SAFFRON: an Adaptive Algorithm for Online Control of the False Discovery Rate*, PMLR 80 (2018): https://proceedings.mlr.press/v80/ramdas18a.html
- *Online multiple hypothesis testing*, review article: https://pmc.ncbi.nlm.nih.gov/articles/PMC7615519/
- Fisher, *Online False Discovery Rate Control for LORD & SAFFRON Under Positive, Local Dependence*: https://arxiv.org/abs/2110.08161
- *Fixed-b Subsampling and the Block Bootstrap: Improved Confidence Sets based on p-Value Calibration*: https://academic.oup.com/jrsssb/article/75/1/161/7075413

### F-02 — Lineage: lifecycle is useful, but discovery provenance and identifier semantics are incomplete

**Accepted in part.** The cycle → cell → spec → attempt → outcome lifecycle, one outcome per spec, and conservation checks C1–C8 are a meaningful improvement. The attempt run header includes code and input hashes for confirmatory execution.

**R1-F02a — candidate identity does not bind the discovery input.** Draft 02 defines:
`cell_id = sha256(grammar_sha, coordinates, D_k id, territory_sha, feature_code_sha)`.
The cycle and CELL minimum fields do not require hashes for the actual discovery input artifacts (or a verifiable immutable data-version identifier). If the bytes behind the same `D_k id` change, the cell identity can remain unchanged. That conflicts with the statement that a changed input produces a new identifier and prevents independent reproduction of the discovery statistic that promoted the spec. Add the discovery input artifact hashes/data-version, the discovery producer/code commit, and the relevant contract/loader identity to the cycle/cell lineage or define an immutable, verifiable `D_k` identity that commits to them. Do not assume a date range or window label is an input hash.

**R1-F02b — “all identifiers are content-derived” is factually inconsistent with the proposed schema.** `cycle_id` is defined as monotonic and `attempt_no` is sequential; neither is content-derived. Separate stable event/sequence identifiers from content fingerprints, and state which fields are expected to change when content changes. This is a specification clarity issue, not a request for a new persistence mechanism.

The persistence alternatives remain Owner-reserved, as required. No store should be selected by the reviewer.

### F-03 — Guarded-confirmation boundary: accepted with limitations

The source description is consistent with the inspected code:
- no machine-readable spec emitter exists;
- registration is a separate manual CLI operation, normally requiring a committed/clean file, with the documented registry-directory override exception;
- guarded kline months are checked at month granularity against a registered ID, file hash and allowed-month list;
- the loader is stateless regarding prior window consumption;
- no existing protocol caller supplies a hypothesis ID to the guarded loader path.

The distinction between synthetic/unguarded work and guarded confirmation is appropriate. The four access-control decisions remain Owner-reserved. No registration, guarded read, or access-control change is authorized by this review.

### F-04 — DL-029 discrepancy: accepted

The canonical `DECISION_LOG.md` at the reviewed branch ref contains no `DL-029` entry. Draft 02 correctly preserves the reference as NOT VERIFIED and does not rely on it or infer an Owner decision. Reconciliation remains Owner-confirmed only.

### Source corrections from Draft 01: accepted

The targeted source re-check supports the Draft 02 corrections:
- EXP-0002 `null` randomizes the outcome sign on event and placebo rows; there is no existing time-shifted null mode.
- `plant` uses random-sign data and adds 5 bps to event rows.
- the moving-block bootstrap code computes the stated p-value from bootstrap means centered on the observed mean; no repository calibration evidence was found.
- the existing Holm call covers four variants within one run.
- the loader's guarded check is month-granular and does not enforce one-time window consumption.
- the counts-only sufficiency code uses the stated 40-unique-BTC-event-day threshold.

These source facts do not validate the bootstrap p-value or make the current loader a consumption ledger.

## 3. Required bounded follow-up

A narrow Draft 03 (or append-only correction section, preserving Draft 02) should:
1. separate classical FDR from mFDR and map P2 procedures to the precise target and dependence assumptions;
2. qualify P4 so optional stopping is not confused with unrestricted cross-hypothesis data reuse;
3. state that A-6/A-7 simulations are diagnostics and cannot alone prove the formal p-value assumptions;
4. bind candidate/cycle lineage to immutable discovery input identity and producer provenance;
5. distinguish sequence IDs from content hashes and correct the “all identifiers are content-derived” claim.

No inferential target, alpha/q value, procedure, persistence mechanism, access-control policy, window plan, scheduler, compute budget, or architecture is selected here. Draft 02 remains PROPOSED / NOT APPROVED and is not ready for Owner approval or implementation authorization.

## 4. Restrictions and execution

No code or tests were run. No protocol, collector, market data, binary artifact, guarded month, registry, access log, Lab, database, service, exchange, runtime or Production resource was accessed or changed. No repository source, configuration, manifest, historical result, or production setting was modified. This review changes documentation only on its own review branch.

## 5. Verdict

**PASS WITH LIMITATIONS — R1 closes the central structural defects in F-01 through F-04 at proposal level. Draft 02 is materially stronger, but the five bounded clarifications in §3 are required before the Owner is asked to select an inferential policy or approve the workflow shape.**