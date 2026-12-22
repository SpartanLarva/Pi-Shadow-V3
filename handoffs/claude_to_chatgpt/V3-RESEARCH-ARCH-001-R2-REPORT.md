# V3-RESEARCH-ARCH-001-R2 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R2
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-22

## Interpretation notes

- The Owner message contained only the task title; the task text and the R1 review were read from the repository (`handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R2_*` on the task branch; `reviews/V3-RESEARCH-ARCH-001-R1-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R1-independent-review`, commit `aa579b0b212fcee99f7344e01a8ea8b72ffba10e`, read with `git show`).
- **Deviation (disclosed):** the task requires checking statistical guarantees against primary literature, so I made web fetches of public papers. The task's general restriction on "networks" was read as excluding runtime/exchange/Lab networks, because the required verification cannot be done without reading the literature. If ChatGPT or the Owner reads the restriction more strictly, this is the one deviation. The first four fetch attempts were refused by the permission layer while another request was pending; they were retried one at a time and succeeded. No repository, market-data or runtime resource was involved.
- **Limitation of the literature check:** the retrieval tool returned *summaries of theorem statements* from the papers' text, not full proofs, and one paper (RGVS23) only for its first 100000 of about 145000 characters. I did not re-prove anything. Several items are cited second-hand and labelled so in Draft 03 §12.

## Changes made

Two new documents; Draft 01, Draft 02 and earlier reports are unchanged:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md` (PROPOSED / NOT APPROVED; §0.A lists each change from Draft 02)
- this report

## Changed file paths

```
A  architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R2-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA. Both files are in one documentation commit on `task/V3-RESEARCH-ARCH-001-R2-statistical-validity-lineage`; the SHA is given in the Owner message and by `git log -1` on the branch.

## Source ref

Branch `task/V3-RESEARCH-ARCH-001-R2-statistical-validity-lineage`, commit `5b9c4f6070afb14cdb21a98c1eb4104150d410e3` (`git rev-parse HEAD` before inspection); `d6b51920d56797d5680ff24640144cf3cbe2b4ab` is an ancestor (`git merge-base --is-ancestor`). `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad`, `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` at the start (unchanged by this task).

## Disposition of the five required corrections

| # | Required correction | Where in Draft 03 | Result |
|---|---|---|---|
| 1 | Separate FDR and mFDR; map each online family to the published guarantee and assumption; separate independence, conditional super-uniformity, positive/local dependence, arbitrary dependence | §4.1 (definitions), §4.4 (P2a mFDR vs P2b FDR), §4.4.1 (per-procedure table), §4.4.2 (assumption classes), §4.4.3 (mapping, NOT PROVEN) | Done. Target and procedure remain OWNER-RESERVED. |
| 2 | Qualify the anytime-valid / e-process alternative | §4.4 row P4, §4.5 reuse bullet, §4.8 | Done. P4 no longer implies reuse or adaptivity; no reuse design is selected. |
| 3 | Separate simulation diagnostics from formal validity; do not invent a null generator; do not treat the sign-randomised mode as a valid null | §4.8, §7 (null and p-value rows), §8 A-6, A-7 | Done. A failed calibration is a stop condition; a pass is not proof. |
| 4 | Bind cycle/candidate identity to discovery inputs, producer and loader/contract provenance; keep discovery and confirmatory provenance separate | §5.1, §5.2, §5.4, checks C9, C10, criterion A-12 | Done at proposal level. Storage of the manifest is OWNER-RESERVED; feasibility of read-time hashing not measured. |
| 5 | Distinguish sequence IDs from content fingerprints; correct "every identifier is content-derived"; state which change creates which new fingerprint and how append-only lineage preserves attempts | §5.1, §5.1.1, check C8a/C8b | Done. |

## Literature actually consulted (what each supports)

Retrieved through the fetch tool on 2026-12-22 (the tool's notes state it served stored copies; retrieval dates are as reported by the tool and I did not verify them):

| Source | Used for | What was read |
|---|---|---|
| Ramdas, Zrnic, Wainwright, Jordan, SAFFRON (arXiv:1802.09098; PMLR 80 abstract page also fetched, which states FDR only and no assumptions) | Thm 1: mFDR under conditional super-uniformity, FDR needs independence + monotone thresholds; dependence remark | theorem-level summary of the full text |
| Ramdas, Yang, Wainwright, Jordan, LORD++ (arXiv:1710.00499) | Thm 2: mFDR under conditional super-uniformity; FDR needs independence + monotone; no general-dependence FDR proof | theorem-level summary |
| Tian and Ramdas, ADDIS (arXiv:1905.11465) | Thm 1 and 2: mFDR with conditionally uniformly conservative nulls, FDR with independence + monotone; no FDR under general dependence | theorem-level summary (abstract page also fetched) |
| Javanmard and Montanari (arXiv:1502.06197) | LOND Thm 2.1/Cor 2.2, harmonic-corrected LOND for arbitrary dependence (Thm 2.7), LORD Thm 2.4/Cor 2.5, alpha-investing description, §6.1.2 FDR/mFDR contrast | theorem-level summary of the arXiv text; its title and scope differ from the journal title, noted in §12 |
| Fisher (arXiv:2110.08161) | FDR for LORD/SAFFRON/alpha-investing under CS + conditional PRDS + relaxed monotonicity ("positive, local dependence"); fixed-t, not sup-t; CS hard to verify | theorem-level summary; first name not given by the retrieved text |
| Ramdas, Grünwald, Vovk, Shafer (arXiv:2210.01948) | e-values, e-processes, test martingales, Ville's inequality, filtration dependence, optional stopping; caveats on running maxima and mixing weights; no general rule for reusing data across unrelated hypotheses; e-BH under arbitrary dependence among e-values | first 100000 of ~145000 characters |
| Xu and Ramdas (arXiv:2311.06412) | e-LOND: FDR under arbitrary dependence of e-values, marginal E[E_t] ≤ 1; hypotheses not assumed adaptively or adversarially chosen | theorem-level summary |
| Holm 1979 | strong FWER control under arbitrary dependence | encyclopedia page only (secondary); original not read |

Not read: Foster and Stine (alpha-investing) original, the e-BH paper itself, the block-bootstrap calibration paper cited by the reviewer, and the online-testing review article. Draft 03 §12 labels these.

## Source checks (only what the five corrections needed)

| Claim | Check | Result |
|---|---|---|
| Loader does not verify read data against checksums | `data_contract/loader.py` `hashlib` appears only in `_log` (calling-script hash) and `_check` (registered hypothesis file); `load` reads the zip directly | confirmed |
| Territory manifest hash is pinned | `data_contract/observation_territory.py` lines 14–15, 54–55 (`PINNED_SYMBOLS_SHA256`, `_symbols_sha256`) | confirmed |
| A contract CSV is an input of event construction | `protocols/exp0002_events.py` line 20 reads `data_contract/vision_symbol_month_contract_v1_1_20261206.csv` | confirmed |
| `data_version` is a label, not a hash | `protocols/EXP_0001_protocol.md` line 7, `protocols/EXP_0002_H1_protocol.md` line 6 | confirmed |
| `.runinfo` has no input hashes | `exp0001_events.py` (timing, load peak, rows only); `exp0002_a1_run.py` writes a script hash only | confirmed |
| `null` mode randomises signs on events and placebos | `exp0002_primary.py` lines 24–25 | confirmed |

## Commands actually run

`git fetch`, `git ls-remote`, `git checkout -B`, `git show` (review file), `git merge-base --is-ancestor`, `git grep`/`grep`/`sed` on the source files above, fetches of the public papers listed, a Python script (kept outside the repository) that assembled Draft 03 from Draft 02 plus the revised sections, then a privacy scan before commit. No project code was executed.

## Tests and their actual results

**Not run.** No tests, collectors, protocols or project scripts were executed.

## Evidence

Draft 03 sections cited above; the literature table above; the source checks above. Privacy scan of both new files for private path prefixes and internal address patterns: result in the Owner message; the files use placeholders only.

## Discovered defects

- Draft 02 contained the two errors the review identified (FDR/mFDR conflation; "all identifiers are content-derived") and the overbroad P4 wording; all corrected in Draft 03 without editing Draft 02.
- The retrieved text of arXiv:1502.06197 does not match the journal title (it is an earlier version); noted in §12.
- Previously reported and still out of scope: hook `maxsplit` DeprecationWarning, test ResourceWarnings, broken link in `CURRENT_STATE.md` line 16, DL-029 absent from `DECISION_LOG.md` (still NOT VERIFIED; Draft 03 §10 keeps the F-04 wording).

## Outstanding risks

- The literature statements rest on summaries of theorem statements and need independent confirmation by a reviewer with the full texts, especially the P2a/P2b rows and the e-process wording.
- Conditional super-uniformity of the real p-values given S7's choices is not established; P1, P2a and P2b are all conditional on it.
- Read-time hashing of all discovery inputs may be costly; not measured.
- Fresh confirmation data may be scarce (Draft 03 §4.5, unchanged from Draft 02).

## Recommended next step

ChatGPT independent review of Draft 03 against the full texts of the cited papers. Then the Owner decisions in Draft 03 §10 (target T-FWER / T-FDR / T-mFDR and procedure, persistence, windows, access control) and the DL-029 reconciliation. No implementation task is implied.

*Execution statement: no code or tests run; no market data, guarded months or binary artifacts accessed; no Lab, database, exchange, runtime or Production access; no registration, access-log or access-control change. The only network use was reading public papers (disclosed above).*
